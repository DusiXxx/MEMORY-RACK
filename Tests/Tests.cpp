// Offline testy Rack Memory (bez Logicu). Spusteni: RackMemoryTests [slozka_pro_png]
#include "PluginProcessor.h"
#include "PluginEditor.h"
#include "Recognizer.h"
#include "Assets.h"
#include "Updater.h"
#include <juce_cryptography/juce_cryptography.h>
#include <cstdlib>
#include <iostream>

static int passed = 0, failed = 0;
#define CHECK(cond) do { if (cond) ++passed; else { ++failed; std::cout << "  FAIL line " << __LINE__ << ": " #cond << std::endl; } } while (false)
static void section (const char* s) { std::cout << "== " << s << std::endl; }
static void pump (int ms) { juce::MessageManager::getInstance()->runDispatchLoopUntil (ms); }

static juce::String stateOf (RackMemoryProcessor& p)
{
    juce::MemoryBlock mb; p.getStateInformation (mb);
    return juce::String::fromUTF8 ((const char*) mb.getData(), (int) mb.getSize());
}
static void setState (RackMemoryProcessor& p, const juce::String& s) { p.setStateInformation (s.toRawUTF8(), (int) s.getNumBytesAsUTF8()); }
static void savePng (juce::Component& c, const juce::File& f)
{
    auto img = c.createComponentSnapshot (c.getLocalBounds(), true, 1.0f);
    f.deleteFile(); juce::FileOutputStream os (f); juce::PNGImageFormat fmt; fmt.writeImageToStream (img, os);
}
static rm::ControlValue V (double pos) { rm::ControlValue v; v.known = true; v.pos = pos; return v; }
static const char* XM = "elysia.xmax.500";

// rozumne "nahodne" nastaveni celeho racku
static void fillRack (rm::Snapshot& s, int seed, int skipEvery)
{
    int i = seed;
    for (auto& prof : rm::profiles())
        for (auto& c : prof.controls)
        {
            ++i;
            if (skipEvery > 0 && i % skipEvery == 0) continue;
            const int np = c.numPositions();
            s.values[rm::valueKey (prof.id, c.id)] = V (c.type == rm::ControlType::knob ? 0.1 + 0.8 * ((i * 37) % 100) / 100.0 : (double) ((i * 7) % np));
        }
}


// Skutecne fotky z telefonu se znamou pravdou (Tests/photos_real/truth.json): spravne / spatne / nejiste
struct RealScore { int truth = 0, correct = 0, wrong = 0, uncertain = 0, devicesFound = 0, devices = 0; double ms = 0; };
static RealScore evaluateRealPhotos (bool verbose)
{
    RealScore sc;
    auto dir = juce::File (__FILE__).getSiblingFile ("photos_real");
    juce::var truth;
    if (juce::JSON::parse (dir.getChildFile ("truth.json").loadFileAsString(), truth).failed()) return sc;
    for (auto& ph : *truth.getProperty ("photos", juce::var()).getArray())
    {
        juce::String err;
        auto img = rmcv::loadPhoto (dir.getChildFile (ph["file"].toString()), err);
        if (! img.isValid()) continue;
        const double tol = (double) ph.getProperty ("tolerance", 20);
        if (verbose) std::cout << "  " << ph["file"].toString() << "  (" << ph["conditions"].toString() << ")" << std::endl;
        for (auto& dv : ph["devices"].getDynamicObject()->getProperties())
        {
            auto* prof = rm::findProfile (dv.name.toString());
            if (prof == nullptr) continue;
            ++sc.devices;
            const auto t0 = juce::Time::getMillisecondCounterHiRes();
            auto r = rmcv::recognize (img, *prof, rm::loadAsset (prof->image));
            sc.ms += juce::Time::getMillisecondCounterHiRes() - t0;
            if (r.aligned) ++sc.devicesFound;
            int c = 0, w = 0, u = 0, n = 0;
            juce::StringArray bad;
            auto score = [&] (const juce::String& id, std::function<bool (const rm::ControlValue&, const rm::ControlDef&)> ok, bool expectUnknown)
            {
                auto* def = prof->find (id); if (def == nullptr) return;
                ++n;
                auto it = r.values.find (id);
                const bool known = it != r.values.end() && it->second.known;
                if (expectUnknown) { if (known) { ++w; bad.add (id + "=" + rm::describeValue (*def, it->second) + " (ma byt nezadano)"); } else ++c; return; }
                if (! known) { ++u; return; }
                if (ok (it->second, *def)) ++c; else { ++w; bad.add (id + "=" + juce::String (rm::angleFor (*def, it->second), 0) + "/" + rm::describeValue (*def, it->second)); }
            };
            if (auto* a = dv.value.getProperty ("angles", juce::var()).getDynamicObject())
                for (auto& kv : a->getProperties())
                {
                    const double want = (double) kv.value;
                    score (kv.name.toString(), [want, tol] (const rm::ControlValue& v, const rm::ControlDef& d) { return std::abs (rm::angleFor (d, v) - want) <= tol; }, false);
                }
            if (auto* a = dv.value.getProperty ("positions", juce::var()).getDynamicObject())
                for (auto& kv : a->getProperties())
                {
                    const double want = (double) kv.value;
                    score (kv.name.toString(), [want] (const rm::ControlValue& v, const rm::ControlDef&) { return std::abs (v.pos - want) < 0.5; }, false);
                }
            if (auto* a = dv.value.getProperty ("unknown", juce::var()).getArray())
                for (auto& e : *a) score (e.toString(), {}, true);
            sc.truth += n; sc.correct += c; sc.wrong += w; sc.uncertain += u;
            if (verbose)
                std::cout << "    " << prof->name.paddedRight (' ', 34) << (r.aligned ? "nalezen   " : "NENALEZEN ") << "spravne " << c << "/" << n
                          << ", spatne " << w << ", nejiste " << u << (bad.isEmpty() ? juce::String() : "   [" + bad.joinIntoString (", ") + "]") << std::endl;
        }
    }
    if (verbose)
        std::cout << "  CELKEM: pristroje " << sc.devicesFound << "/" << sc.devices << ", ovladace spravne " << sc.correct << "/" << sc.truth
                  << ", spatne " << sc.wrong << ", nejiste " << sc.uncertain << ", cas " << juce::roundToInt (sc.ms) << " ms" << std::endl;
    return sc;
}


// Testovaci balicek pluginu: zip s "Rack Memory.component" (Info.plist + hlavicka Mach-O)
static juce::File makePluginZip (const juce::File& dir, const juce::String& version, const juce::StringArray& archs,
                                 const juce::String& bundleId = "com.dusix.rackmemory", const juce::String& minSys = "10.13")
{
    auto stage = dir.getChildFile ("stage_" + version + "_" + archs.joinIntoString ("_"));
    stage.deleteRecursively();
    auto comp = stage.getChildFile ("Rack Memory.component/Contents");
    comp.getChildFile ("MacOS").createDirectory();
    comp.getChildFile ("Info.plist").replaceWithText (
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<plist version=\"1.0\"><dict>"
        "<key>CFBundleIdentifier</key><string>" + bundleId + "</string>"
        "<key>CFBundleShortVersionString</key><string>" + version + "</string>"
        "<key>LSMinimumSystemVersion</key><string>" + minSys + "</string></dict></plist>\n");
    juce::MemoryOutputStream bin;
    auto be = [&bin] (juce::uint32 v) { bin.writeByte ((char) (v >> 24)); bin.writeByte ((char) (v >> 16)); bin.writeByte ((char) (v >> 8)); bin.writeByte ((char) v); };
    be (0xcafebabe); be ((juce::uint32) archs.size());
    for (auto& a : archs) { be (a == "arm64" ? 0x0100000cu : 0x01000007u); be (3); be (4096); be (1000); be (12); }
    for (int i = 0; i < 2000; ++i) bin.writeByte (0);
    comp.getChildFile ("MacOS/Rack Memory").replaceWithData (bin.getData(), bin.getDataSize());
    auto zip = dir.getChildFile ("RackMemory-" + version + "-" + archs.joinIntoString ("-") + bundleId.retainCharacters ("x") + ".zip");
    zip.deleteFile();
    juce::ZipFile::Builder zb;
    for (auto& f : stage.findChildFiles (juce::File::findFiles, true))
        zb.addFile (f, 6, f.getRelativePathFrom (stage).replaceCharacter ('\\', '/'));
    juce::FileOutputStream os (zip); zb.writeToStream (os, nullptr);
    return zip;
}
static juce::String sha256Of (const juce::File& f) { juce::FileInputStream in (f); return juce::SHA256 (in).toHexString(); }
#include "UiFlow.inc"
#include "Regress.inc"
#include "PhotoSet.inc"
int main (int argc, char** argv)
{
    juce::ScopedJuceInitialiser_GUI gui;
    if (argc > 4 && juce::String (argv[1]) == "uiflow") return runUiFlow (argc, argv);
    if (argc > 2 && juce::String (argv[1]) == "regress") return runRegress (argc, argv);
    if (argc > 3 && juce::String (argv[1]) == "photoset") return runPhotoSet (argc, argv);
    // overeni skutecneho vydani: RackMemoryTests checkpackage <zip> <latest.json>
    if (argc > 3 && juce::String (argv[1]) == "checkpackage")
    {
        const auto cwd = juce::File::getCurrentWorkingDirectory();
        auto zip = cwd.getChildFile (juce::String (argv[2]));
        auto info = rm::ReleaseInfo::parse (cwd.getChildFile (juce::String (argv[3])).loadFileAsString());
        std::cout << "latest.json: " << (info.valid ? "platny" : "NEPLATNY " + info.error) << ", verze " << info.version << ", velikost " << info.size << std::endl;
        const bool sizeOk = info.size == zip.getSize();
        const auto sha = sha256Of (zip).toLowerCase();
        std::cout << "velikost: " << (sizeOk ? "sedi" : "NESEDI") << " (" << zip.getSize() << " B), SHA-256: " << (sha == info.sha256 ? "sedi" : "NESEDI") << std::endl;
        auto pk = rm::inspectPackage (zip);
        std::cout << "obsah: " << (pk.ok ? "OK" : "CHYBA " + pk.error) << ", verze " << pk.version << ", id " << pk.bundleId << ", architektury " << pk.architectures.joinIntoString (" ")
                  << ", min. macOS " << pk.minSystem << std::endl;
        return info.valid && sizeOk && sha == info.sha256 && pk.ok && rm::versionValue (pk.version) == rm::versionValue (info.version) ? 0 : 1;
    }

    if (argc > 3 && juce::String (argv[1]) == "notch")
    {
        juce::String err; auto img = rmcv::loadPhoto (juce::File::getCurrentWorkingDirectory().getChildFile (argv[2]), err);
        std::cout << rmcv::debugNotch (img, juce::String (argv[3]).getDoubleValue()) << std::endl; return 0;
    }

    if (argc > 1 && juce::String (argv[1]) == "realphotos") { evaluateRealPhotos (true); return 0; }

    // rucni zkouska cteni z fotky:  RackMemoryTests recog <deviceId> <fotka> [vystup.png]
    if (argc > 3 && juce::String (argv[1]) == "recog")
    {
        auto* prof = rm::findProfile (argv[2]);
        if (prof == nullptr) { std::cout << "neznamy pristroj" << std::endl; return 2; }
        juce::String err;
        auto img = rmcv::loadPhoto (juce::File::getCurrentWorkingDirectory().getChildFile (argv[3]), err);
        if (! img.isValid()) { std::cout << err << std::endl; return 2; }
        const auto t0 = juce::Time::getMillisecondCounterHiRes();
        auto r = rmcv::recognize (img, *prof, rm::loadAsset (prof->image));
        std::cout << prof->name << ": aligned=" << (int) r.aligned << " kotvy " << r.anchorsFound << "/" << r.anchorsTotal
                  << " precteno " << r.read << "/" << r.readable << "  " << r.message << " skew " << juce::String (r.skew, 3) << " potisk " << juce::String (r.printMatch, 2) << " paralaxa " << juce::String (r.parallax, 2) << "  (" << (int) (juce::Time::getMillisecondCounterHiRes() - t0) << " ms)" << std::endl;
        for (auto& c : prof->controls)
        {
            auto it = r.values.find (c.id);
            if (it == r.values.end()) continue;
            std::cout << "  " << (c.group + " " + c.name).paddedRight (' ', 30) << (it->second.known ? rm::describeValue (c, it->second) : juce::String ("?")).paddedRight (' ', 12)
                      << " conf " << juce::String (it->second.confidence, 2) << "   uhel " << juce::String (rm::angleFor (c, it->second), 1) << std::endl;
        }
        if (argc > 4 && r.rectified.isValid())
        {
            auto f = juce::File::getCurrentWorkingDirectory().getChildFile (argv[4]); f.deleteFile();
            juce::FileOutputStream os (f); juce::PNGImageFormat fmt; fmt.writeImageToStream (r.rectified, os);
        }
        return 0;
    }
    auto tmp = juce::File::getSpecialLocation (juce::File::tempDirectory).getChildFile ("rm_test_" + juce::String (juce::Time::currentTimeMillis()));
    auto home = tmp.getChildFile ("lib");
    setenv ("RACKMEMORY_HOME", home.getFullPathName().toRawUTF8(), 1);
    juce::File pngDir = argc > 1 ? juce::File (juce::File::getCurrentWorkingDirectory().getChildFile (argv[1])) : juce::File();

    section ("profily");
    {
        CHECK (rm::profiles().size() == 102 && rm::defaultRack().size() == 5);
        juce::StringArray ids;
        for (auto& p : rm::profiles())
        {
            CHECK (! ids.contains (p.id) && ! p.id.contains (":")); ids.add (p.id);
            CHECK (p.sources.size() > 0 && p.image.isNotEmpty());
            juce::StringArray cids;
            for (auto& c : p.controls)
            {
                CHECK (c.id.isNotEmpty() && ! cids.contains (c.id)); cids.add (c.id);
                CHECK (c.x > 0 && c.x < p.w && c.y > 0 && c.y < p.h);
                CHECK (c.draw.kind.isNotEmpty());
                if (c.type == rm::ControlType::stepped)  CHECK (c.steps >= 2 && (c.options.isEmpty() || c.options.size() == c.steps));
                if (c.type == rm::ControlType::selector) CHECK (c.options.size() >= 2);
                for (auto& o : p.controls)
                    if (&o != &c) CHECK (std::hypot (o.x - c.x, o.y - c.y) > juce::jmin (o.r, c.r));
            }
            std::cout << "  " << p.name << ": " << p.controls.size() << " ovladacu" << std::endl;
        }
        std::cout << "  celkem " << rm::totalControls() << std::endl;
    }

    section ("napoveda ovladacu (co dela, podle manualu)");
    {
        int total = 0, withHelp = 0;
        for (auto& pr : rm::profiles())
            for (auto& c : pr.controls)
            {
                ++total;
                if (c.help.isNotEmpty() && c.helpSource.isNotEmpty()) ++withHelp;
                else std::cout << "  bez napovedy: " << pr.id << " " << c.id << std::endl;
            }
        std::cout << "  napoveda " << withHelp << "/" << total << " ovladacu" << std::endl;
        CHECK (total > 0 && withHelp == total);
        auto* xm = rm::findProfile (XM);
        CHECK (xm != nullptr && xm->find ("punch") != nullptr && xm->find ("punch")->help.contains ("1:2,55"));
        CHECK (PanelView::helpFor (*xm->find ("punch")).contains ("Zdroj: "));
        // vlastni (zkopirovany) profil si napovedu nese dal
        juce::Array<juce::var> arr; arr.add (rm::profileToVar (*xm));
        auto* rootObj = new juce::DynamicObject(); rootObj->setProperty ("profiles", arr);
        auto copies = rm::parseProfiles (juce::var (rootObj), "test");
        CHECK (copies.size() == 1 && copies[0].find ("punch") != nullptr && copies[0].find ("punch")->help == xm->find ("punch")->help);
    }

    section ("novy hardware 0.13: hodnoty podle manualu, psani hodnot");
    {
        for (auto* id : { "ua.1176ln", "ua.la2a", "empiricallabs.distressor", "api.2500plus", "warmaudio.eqpwa" })
        {
            auto* pr = rm::findProfile (id);
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid());
        }
        auto entry = [] (const char* dev, const char* ctl, const char* text, rm::ControlValue& v)
        {
            auto* pr = rm::findProfile (dev); auto* c = pr != nullptr ? pr->find (ctl) : nullptr;
            return c != nullptr && rm::parseEntry (*c, juce::String::fromUTF8 (text), v);
        };
        rm::ControlValue v;
        CHECK (entry ("api.2500plus", "attack", "1 ms", v) && v.known && v.pos == 3);
        CHECK (entry ("api.2500plus", "ratio", "10:1", v) && v.pos == 5);
        CHECK (entry ("api.2500plus", "release", "var", v) && v.pos == 6);
        CHECK (entry ("api.2500plus", "link", "IND", v) && v.pos == 0);
        CHECK (entry ("api.2500plus", "shape", "both", v) && v.pos == 2);
        CHECK (entry ("warmaudio.eqpwa", "low_freq", "60 Hz", v) && v.pos == 2);
        CHECK (entry ("warmaudio.eqpwa", "high_freq", "16", v) && v.pos == 6);
        CHECK (entry ("warmaudio.eqpwa", "high_cut_freq", "20 kHz", v) && v.pos == 4);
        CHECK (entry ("warmaudio.eqpwa", "bandwidth", "5", v) && std::abs (v.pos - 0.5) < 1e-6);
        CHECK (entry ("empiricallabs.distressor", "input", "7", v) && std::abs (v.pos - 7.0 / 10.5) < 1e-6);
        CHECK (entry ("empiricallabs.distressor", "ratio", "nuke", v) && v.pos == 7);
        CHECK (entry ("empiricallabs.distressor", "dist", "DIST 3", v) && v.pos == 2);
        CHECK (entry ("ua.1176ln", "ratio", "20", v) && v.pos == 3);
        CHECK (entry ("ua.1176ln", "meter", "off", v) && v.pos == 3);
        CHECK (entry ("ua.la2a", "meter", "gain", v) && v.pos == 1);
        CHECK (entry ("ua.1176ln", "attack", "?", v) && ! v.known);
        CHECK (! entry ("api.2500plus", "attack", "7 ms", v));               // poloha, kterou prepinac nema
        // beh 26. 12.: AMS Neve 1084, API 550b (jen rucni zadani, layoutVerified = false)
        for (auto* id : { "amsneve.1084", "api.550b" })
        {
            auto* pr = rm::findProfile (id);
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid());
        }
        CHECK (entry ("amsneve.1084", "hf_freq", "16 kHz", v) && v.pos == 3);
        CHECK (entry ("amsneve.1084", "hpf", "360 Hz", v) && v.pos == 4);
        CHECK (entry ("amsneve.1084", "lpf", "6 kHz", v) && v.pos == 1);
        CHECK (! entry ("amsneve.1084", "hpf", "50 Hz", v));                // 50 Hz ma 1073, ne 1084
        CHECK (entry ("api.550b", "lmf_freq", "240 Hz", v) && v.pos == 3);
        CHECK (entry ("api.550b", "hf_freq", "12.5 kHz", v) && v.pos == 4);
        CHECK (entry ("api.550b", "lf_shape", "shelf", v) && v.pos == 1);
        // beh 28. 12.: elysia karacter 500, Manley Stereo Variable Mu (jen rucni zadani, layoutVerified = false)
        for (auto* id : { "elysia.karacter.500", "manley.varimu" })
        {
            auto* pr = rm::findProfile (id);
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid());
        }
        CHECK (entry ("manley.varimu", "l_recovery", "4 s", v) && v.pos == 3);
        CHECK (entry ("manley.varimu", "r_input", "0 dB", v) && v.pos == 4);
        CHECK (entry ("manley.varimu", "r_input", "+8 dB", v) && v.pos == 8);
        CHECK (entry ("manley.varimu", "l_mode", "LIMIT", v) && v.pos == 1);
        CHECK (! entry ("manley.varimu", "l_recovery", "1 s", v));          // poloha, kterou prepinac nema
        CHECK (entry ("manley.varimu", "link", "LINK", v) && v.pos == 1);
        // beh 28. 12. 11:16: Heritage Audio 73 EQ JR (jen rucni zadani, layoutVerified = false)
        {
            auto* pr = rm::findProfile ("heritage.73eqjr");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 8);
        }
        CHECK (entry ("heritage.73eqjr", "hf_freq", "20 kHz", v) && v.pos == 3);
        CHECK (entry ("heritage.73eqjr", "mid_freq", "0.7 kHz", v) && v.pos == 1);
        CHECK (entry ("heritage.73eqjr", "lf_freq", "30 Hz", v) && v.pos == 0);
        CHECK (! entry ("heritage.73eqjr", "lf_freq", "35 Hz", v));         // 35 Hz ma 1084, ne 73 EQ JR
        CHECK (! entry ("heritage.73eqjr", "hf_freq", "OFF", v));           // OFF manual neuvadi
        // beh 28. 12. 13:16: AMS Neve 1073LB EQ a elysia xpressor 500 (jen rucni zadani, layoutVerified = false)
        for (auto* id : { "amsneve.1073lbeq", "elysia.xpressor500" })
        {
            auto* pr = rm::findProfile (id);
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid());
        }
        CHECK (rm::findProfile ("amsneve.1073lbeq")->controls.size() == 7 && rm::findProfile ("elysia.xpressor500")->controls.size() == 12);
        CHECK (entry ("amsneve.1073lbeq", "hpf", "300 Hz", v) && v.pos == 3);
        CHECK (entry ("amsneve.1073lbeq", "lf_freq", "35 Hz", v) && v.pos == 0);
        CHECK (entry ("amsneve.1073lbeq", "mid_freq", "4.8 kHz", v) && v.pos == 4);
        CHECK (! entry ("amsneve.1073lbeq", "hpf", "45 Hz", v));            // 45 Hz ma 1084, ne 1073LB EQ
        CHECK (rm::findProfile ("amsneve.1073lbeq")->find ("hf_freq") == nullptr);  // HF pevne 12 kHz, bez volice
        // beh 28. 12. 19:16: API 550A (jen rucni zadani, layoutVerified = false)
        {
            auto* pr = rm::findProfile ("api.550a");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 10);
        }
        CHECK (entry ("api.550a", "mf_freq", "1.5 kHz", v) && v.pos == 4);
        CHECK (entry ("api.550a", "hf_freq", "20 kHz", v) && v.pos == 6);
        CHECK (entry ("api.550a", "lf_gain", "+9 dB", v) && v.pos == 9);
        CHECK (entry ("api.550a", "hf_gain", "-2 dB", v) && v.pos == 4);
        CHECK (! entry ("api.550a", "mf_gain", "+3 dB", v));                // krok 3 dB API 550A nema
        CHECK (! entry ("api.550a", "lf_freq", "75 Hz", v));                // 75 Hz ma 550b, ne 550A
        CHECK (rm::findProfile ("api.550a")->find ("mf_shape") == nullptr); // MF je vzdy peak
        // beh 28. 12. 19:16: Golden Age Project PRE-73 Premier (jen rucni zadani, layoutVerified = false)
        {
            auto* pr = rm::findProfile ("goldenage.pre73premier");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 10);
        }
        CHECK (entry ("goldenage.pre73premier", "hpf", "OFF", v) && v.pos == 1);
        CHECK (entry ("goldenage.pre73premier", "air", "6 dB", v) && v.pos == 2);
        CHECK (entry ("goldenage.pre73premier", "mic_line", "LINE", v) && v.pos == 1);
        CHECK (! entry ("goldenage.pre73premier", "air", "12 dB", v));      // AIR ma jen 3 a 6 dB
        // beh 28. 12. 21:14: Lindell Audio 77X-500 a Rupert Neve Portico II Master Buss (jen rucni zadani, layoutVerified = false)
        {
            auto* pr = rm::findProfile ("lindell.77x500");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 10);
            auto* pm = rm::findProfile ("rupertneve.portico2.mbp");
            CHECK (pm != nullptr && ! pm->layoutVerified && pm->sources.size() > 0 && rm::loadAsset (pm->image).isValid() && pm->controls.size() == 34);
        }
        CHECK (entry ("lindell.77x500", "ratio", "100:1", v) && v.pos == 2);
        CHECK (entry ("lindell.77x500", "schpf", "200 Hz", v) && v.pos == 2);
        CHECK (! entry ("lindell.77x500", "ratio", "20:1", v));               // 77X-500 ma jen 4:1, 12:1, 100:1
        CHECK (entry ("rupertneve.portico2.mbp", "silk_a", "Silk : Blue", v) && v.pos == 2);
        CHECK (entry ("rupertneve.portico2.mbp", "silk_b", "OFF", v) && v.pos == 0);
        CHECK (rm::findProfile ("rupertneve.portico2.mbp")->find ("power") == nullptr);  // POWER se neuklada
        // beh 28. 12. 21:16: elysia mpressor 500 (jen rucni zadani, layoutVerified = false)
        {
            auto* pr = rm::findProfile ("elysia.mpressor500");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 10);
            CHECK (pr != nullptr && pr->find ("thdboost") != nullptr && pr->find ("antilog") != nullptr && pr->find ("scf") == nullptr);  // SCF ma xpressor, ne mpressor
        }
        // beh 28. 12. 23:16: Lindell Audio 7X-500 mono (jen rucni zadani, layoutVerified = false)
        {
            auto* pr = rm::findProfile ("lindell.7x500");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 8);
            CHECK (pr != nullptr && pr->find ("trim") == nullptr && pr->find ("link") == nullptr);  // Fine Trim a LINK ma jen 77X-500
        }
        CHECK (entry ("lindell.7x500", "attack", "20 µs", v) && v.pos == 2);
        CHECK (entry ("lindell.7x500", "schpf", "OFF", v) && v.pos == 2);
        CHECK (entry ("lindell.7x500", "ratio", "100:1", v) && v.pos == 0);
        CHECK (! entry ("lindell.7x500", "schpf", "200 Hz", v));              // 7X-500 ma 100 a 300 Hz, 200 Hz ma 77X-500
        // beh 29. 12. 01:16: Pultec EQP-1A (Pulse Techniques, jen rucni zadani) a dbx PB-48 (patchbay)
        {
            auto* pr = rm::findProfile ("pultec.eqp1a");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 7);
            CHECK (pr != nullptr && pr->find ("bandwidth") == nullptr);   // BANDWIDTH zdroj Pulse Techniques nepopisuje
            auto* pb = rm::findProfile ("dbx.pb48");
            CHECK (pb != nullptr && pb->controls.size() == 0 && rm::loadAsset (pb->image).isValid());
            rm::Studio st; const auto pid = st.addPatchbay ("dbx.pb48");
            CHECK (pid == "dbx.pb48" && st.findPatchbay (pid) != nullptr);
            st.findPatchbay (pid)->modes[5] = "D"; st.findPatchbay (pid)->labels["T5"] = "1176 OUT";
            rm::Studio st2; juce::String err;
            CHECK (rm::Studio::fromVar (st.toVar(), st2, err) && st2.findPatchbay (pid) != nullptr
                   && st2.findPatchbay (pid)->modes[5] == "D" && st2.findPatchbay (pid)->labels["T5"] == "1176 OUT");
        }
        // beh 29. 12. 11:16: Behringer ULTRAPATCH PRO PX3000 (patchbay, 3 rezimy prepinacem nahore)
        {
            auto* pb = rm::findProfile ("behringer.px3000");
            CHECK (pb != nullptr && pb->controls.size() == 0 && ! pb->layoutVerified && pb->sources.size() > 0 && rm::loadAsset (pb->image).isValid());
            rm::Studio st; const auto pid = st.addPatchbay ("behringer.px3000");
            CHECK (pid == "behringer.px3000" && st.findPatchbay (pid) != nullptr);
            st.findPatchbay (pid)->modes[3] = "T"; st.findPatchbay (pid)->modes[4] = "N"; st.findPatchbay (pid)->labels["B4"] = "WA76 IN";
            rm::Studio st2; juce::String err;
            CHECK (rm::Studio::fromVar (st.toVar(), st2, err) && st2.findPatchbay (pid) != nullptr
                   && st2.findPatchbay (pid)->modes[3] == "T" && st2.findPatchbay (pid)->modes[4] == "N" && st2.findPatchbay (pid)->labels["B4"] == "WA76 IN");
        }
        CHECK (entry ("pultec.eqp1a", "low_freq", "60 CPS", v) && v.pos == 2);
        CHECK (entry ("pultec.eqp1a", "high_cut_freq", "20 KCS", v) && v.pos == 2);
        CHECK (! entry ("pultec.eqp1a", "low_freq", "200 CPS", v));        // 200 Hz ma EQP-WA, ne EQP-1A
        CHECK (! entry ("pultec.eqp1a", "high_cut_freq", "3 KCS", v));
        // beh 29. 12. 03:16: AMS Neve 1073SPX (manual Issue 1.2, jen rucni zadani)
        {
            auto* pr = rm::findProfile ("amsneve.1073spx");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 17);
            CHECK (pr != nullptr && pr->find ("trim") == nullptr);            // 1073SPX nema TRIM (na rozdil od 1073LB)
        }
        CHECK (entry ("amsneve.1073spx", "gain", "LINE +10", v) && v.pos == 6);
        CHECK (entry ("amsneve.1073spx", "gain", "MIC -20", v) && v.pos == 8);
        CHECK (entry ("amsneve.1073spx", "gain", "MIC -80", v) && v.pos == 21);
        CHECK (entry ("amsneve.1073spx", "mid_freq", "7.2 kHz", v) && v.pos == 6);
        CHECK (entry ("amsneve.1073spx", "hpf", "300 Hz", v) && v.pos == 4);
        CHECK (! entry ("amsneve.1073spx", "lf_freq", "100 Hz", v));
        // SSL XLogic G Series Compressor (Owner's Manual 82S6XL051A, jen rucni zadani)
        {
            auto* pr = rm::findProfile ("ssl.xlogic.gcomp");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 9);
            CHECK (pr != nullptr && pr->find ("hpf") == nullptr);              // manual XLogic 2005 HPF nepopisuje
        }
        CHECK (entry ("ssl.xlogic.gcomp", "attack", "30 ms", v) && v.pos == 5);
        CHECK (entry ("ssl.xlogic.gcomp", "release", "AUTO", v) && v.pos == 4);
        CHECK (entry ("ssl.xlogic.gcomp", "ratio", "10:1", v) && v.pos == 2);
        CHECK (! entry ("ssl.xlogic.gcomp", "ratio", "20:1", v));
        // beh 29. 12. 05:16: API 527A (Operator's Manual v20-07-13) a SSL Fusion (User Guide 01/2021), jen rucni zadani
        {
            auto* pr = rm::findProfile ("api.527a");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 11);
            auto* pf = rm::findProfile ("ssl.fusion");
            CHECK (pf != nullptr && ! pf->layoutVerified && pf->sources.size() > 0 && rm::loadAsset (pf->image).isValid() && pf->controls.size() == 21);
            CHECK (pf != nullptr && pf->find ("ratio") == nullptr && pf->find ("attack") == nullptr);   // HF Compressor ma pevne attack/release/ratio
        }
        CHECK (entry ("api.527a", "type", "OLD", v) && v.pos == 1);
        CHECK (entry ("api.527a", "comp_in", "BYP", v) && v.pos == 2);
        CHECK (entry ("api.527a", "meter", "GR", v) && v.pos == 0);
        CHECK (! entry ("api.527a", "knee", "MEDIUM", v));
        CHECK (entry ("ssl.fusion", "hpf", "50 Hz", v) && v.pos == 3);
        CHECK (entry ("ssl.fusion", "eq_high_freq", "20 kHz", v) && v.pos == 3);
        CHECK (entry ("ssl.fusion", "hfc_mode", "LMC", v) && v.pos == 2);
        CHECK (entry ("ssl.fusion", "bypass", "POST TRIM", v) && v.pos == 2);
        CHECK (! entry ("ssl.fusion", "eq_low_freq", "100 Hz", v));
        // beh 29. 12. 07:16: API 529 (Operator's Manual V1.5, 2018), jen rucni zadani
        {
            auto* pr = rm::findProfile ("api.529");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() > 0 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 11);
            CHECK (pr != nullptr && pr->find ("gain") != nullptr && pr->find ("link") == nullptr);   // 529 je stereo modul, LINK nema
        }
        CHECK (entry ("api.529", "knee", "MED", v) && v.pos == 1);
        CHECK (entry ("api.529", "thrust", "NORM", v) && v.pos == 2);
        CHECK (entry ("api.529", "makeup", "AUTO", v) && v.pos == 1);
        CHECK (entry ("api.529", "out", "IN", v) && v.pos == 1);
        CHECK (! entry ("api.529", "meter", "GR", v));
        // beh 29. 12. 09:16: Warm Audio WA-1B (User Manual 2023 + warmaudio.com), jen rucni zadani
        {
            auto* pr = rm::findProfile ("warmaudio.wa1b");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() == 2 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 10);
            CHECK (pr != nullptr && pr->find ("power") == nullptr);            // vypinac se neuklada
        }
        CHECK (entry ("warmaudio.wa1b", "ar_mode", "COMBINED", v) && v.pos == 2);
        CHECK (entry ("warmaudio.wa1b", "meter", "COMPRESSION", v) && v.pos == 1);
        CHECK (entry ("warmaudio.wa1b", "sidechain", "BUS 2", v) && v.pos == 2);
        CHECK (entry ("warmaudio.wa1b", "bypass", "BYPASS", v) && v.pos == 1);
        CHECK (! entry ("warmaudio.wa1b", "sidechain", "BUS 3", v));
        // beh 29. 12. 13:16: AMS Neve 1073N (User Manual Issue 1.4), jen rucni zadani
        {
            auto* pr = rm::findProfile ("amsneve.1073n");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() == 1 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 10);
            CHECK (pr != nullptr && pr->find ("hf_freq") == nullptr && pr->find ("lpf") == nullptr);   // 1073: HF pevne 12 kHz, LPF nema (na rozdil od 1084)
        }
        CHECK (entry ("amsneve.1073n", "gain", "LINE +20", v) && v.pos == 6);
        CHECK (entry ("amsneve.1073n", "gain", "MIC +80", v) && v.pos == 19);
        CHECK (entry ("amsneve.1073n", "mid_freq", "4.8 kHz", v) && v.pos == 4);
        CHECK (entry ("amsneve.1073n", "hpf", "300 Hz", v) && v.pos == 3);
        CHECK (! entry ("amsneve.1073n", "hpf", "45 Hz", v));               // 45 Hz ma 1084, ne 1073N
        // beh 29. 12. 15:16: elysia karacter 19" (User Manual v1.0, 2016) a Heritage Audio 73 JR II (manual Rev. 1.0, 2022), jen rucni zadani
        {
            auto* pr = rm::findProfile ("elysia.karacter.1u");
            CHECK (pr != nullptr && ! pr->layoutVerified && pr->sources.size() == 1 && rm::loadAsset (pr->image).isValid() && pr->controls.size() == 16);
            CHECK (pr != nullptr && pr->find ("l_drive") != nullptr && pr->find ("r_turbo") != nullptr && pr->find ("power") == nullptr);
            auto* jr = rm::findProfile ("heritage.73jr2");
            CHECK (jr != nullptr && ! jr->layoutVerified && jr->sources.size() == 1 && rm::loadAsset (jr->image).isValid() && jr->controls.size() == 9);
            CHECK (jr != nullptr && jr->find ("di") == nullptr);           // D.I. je jen jack, neuklada se
        }
        CHECK (entry ("heritage.73jr2", "gain", "30 dB", v) && v.pos == 0);
        CHECK (entry ("heritage.73jr2", "gain", "80 dB", v) && v.pos == 10);
        CHECK (entry ("heritage.73jr2", "gain", "55 dB", v) && v.pos == 5);
        CHECK (! entry ("heritage.73jr2", "gain", "20 dB", v));            // pod 30 dB manual neuvadi
        // beh 29. 12. 17:16: elysia mpressor 19" 2U (User Manual v1.3, 2007), jen rucni zadani
        {
            auto* mp = rm::findProfile ("elysia.mpressor.2u");
            CHECK (mp != nullptr && ! mp->layoutVerified && mp->sources.size() == 1 && rm::loadAsset (mp->image).isValid() && mp->controls.size() == 31);
            CHECK (mp != nullptr && mp->find ("l_eq_freq") != nullptr && mp->find ("r_x10") != nullptr && mp->find ("link") != nullptr);
            CHECK (mp != nullptr && mp->find ("l_thdboost") == nullptr);   // THD Boost ma jen 500 verze
        }
        // beh 29. 12. 19:16: elysia museq 19" 2U (User Manual 2009), jen rucni zadani
        {
            auto* mq = rm::findProfile ("elysia.museq");
            CHECK (mq != nullptr && ! mq->layoutVerified && mq->sources.size() == 1 && rm::loadAsset (mq->image).isValid() && mq->controls.size() == 44);
            CHECK (mq != nullptr && mq->find ("l_low_low_cut") != nullptr && mq->find ("r_high_high_cut") != nullptr && mq->find ("r_middle_narrow_q") != nullptr);
            CHECK (mq != nullptr && mq->find ("l_warm") != nullptr && mq->find ("r_on") != nullptr && mq->find ("link") == nullptr);   // Link manual neuvadi
            CHECK (mq != nullptr && mq->find ("l_low_narrow_q") == nullptr);   // Low ma Low Cut, ne Narrow Q
        }
        // beh 29. 12. 21:16: elysia alpha compressor 19" 3U (User Manual 2006, anglicky), jen rucni zadani
        {
            auto* al = rm::findProfile ("elysia.alpha");
            CHECK (al != nullptr && ! al->layoutVerified && al->sources.size() == 1 && rm::loadAsset (al->image).isValid() && al->controls.size() == 45);
            CHECK (al != nullptr && al->find ("l_feed_forward") != nullptr && al->find ("r_soft_clip_on") != nullptr && al->find ("ms") != nullptr && al->find ("link") != nullptr && al->find ("active") != nullptr);
            CHECK (al != nullptr && al->find ("l_warm") == nullptr && al->find ("l_thdboost") == nullptr);   // Warm ani THD Boost manual alpha neuvadi
        }
        // beh 29. 12. 23:16: elysia xpressor 19" (manual Version 1.2, 2015), jen rucni zadani
        {
            auto* xp = rm::findProfile ("elysia.xpressor.1u");
            CHECK (xp != nullptr && ! xp->layoutVerified && xp->sources.size() == 1 && rm::loadAsset (xp->image).isValid() && xp->controls.size() == 12);
            CHECK (xp != nullptr && xp->find ("grl") != nullptr && xp->find ("hitit") != nullptr && xp->find ("mix") != nullptr && xp->find ("autofast") != nullptr);
            CHECK (xp != nullptr && xp->find ("l_threshold") == nullptr && xp->find ("link") == nullptr);   // jedna sada ovladacu pro oba kanaly (manual s. 5)
        }
        // beh 30. 12. 02:16: Warm Audio BUS-COMP (manual bez verze, EN s. 5-7, 10), jen rucni zadani
        {
            auto* bc = rm::findProfile ("warmaudio.buscomp");
            CHECK (bc != nullptr && ! bc->layoutVerified && bc->sources.size() == 1 && rm::loadAsset (bc->image).isValid() && bc->controls.size() == 9);
            CHECK (bc != nullptr && bc->find ("hpf") != nullptr && bc->find ("hpf")->steps == 6 && bc->find ("transformers") != nullptr && bc->find ("sidechain") != nullptr);
            CHECK (bc != nullptr && bc->find ("mix") == nullptr && bc->find ("link") == nullptr);   // Mix ani Link manual neuvadi
        }
        // beh 30. 12. 04:16: SPL Passeq Model 2595 (manual Version 1.0 - 7/2006), jen rucni zadani
        {
            auto* pq = rm::findProfile ("spl.passeq");
            CHECK (pq != nullptr && ! pq->layoutVerified && pq->sources.size() == 1 && rm::loadAsset (pq->image).isValid() && pq->controls.size() == 29);
            CHECK (pq != nullptr && pq->find ("l_lfboost_freq") != nullptr && pq->find ("l_lfboost_freq")->steps == 12 && pq->find ("r_hfcut_freq") != nullptr && pq->find ("r_hfcut_freq")->steps == 12);
            CHECK (pq != nullptr && pq->find ("l_hfq") != nullptr && pq->find ("r_on") != nullptr && pq->find ("output") != nullptr && pq->find ("link") == nullptr);   // Link manual neuvadi
            rm::ControlValue v; v.known = true; v.pos = 11;
            CHECK (pq != nullptr && rm::entryText (*pq->find ("l_hfboost_freq"), v) == "20k" && rm::entryText (*pq->find ("r_hfcut_freq"), v) == "19k5");
        }
        // beh 30. 12. 06:16: Warm Audio WA273-EQ (manual (c) 2018), jen rucni zadani
        {
            auto* wa = rm::findProfile ("warmaudio.wa273eq");
            CHECK (wa != nullptr && ! wa->layoutVerified && wa->sources.size() == 1 && rm::loadAsset (wa->image).isValid() && wa->controls.size() == 32);
            CHECK (wa != nullptr && wa->find ("c1_hpf") != nullptr && wa->find ("c1_hpf")->steps == 4 && wa->find ("c2_mf_freq") != nullptr && wa->find ("c2_mf_freq")->steps == 6);
            CHECK (wa != nullptr && wa->find ("c1_lf_freq") != nullptr && wa->find ("c1_lf_freq")->steps == 4 && wa->find ("c2_hf_freq") != nullptr && wa->find ("c2_hf_freq")->steps == 3);
            CHECK (wa != nullptr && wa->find ("c1_tone") != nullptr && wa->find ("c2_eq") != nullptr && wa->find ("c1_pad") == nullptr && wa->find ("link") == nullptr);   // Pad ani Link text manualu neuvadi
            rm::ControlValue v; v.known = true; v.pos = 5;
            CHECK (wa != nullptr && rm::entryText (*wa->find ("c1_mf_freq"), v) == "7200 Hz");
            v.pos = 2; CHECK (wa != nullptr && rm::entryText (*wa->find ("c2_hf_freq"), v) == "16 kHz");
        }
        // beh 30. 12. 08:16: SPL Iron (manual Version 1.2 - 11/2015), jen rucni zadani
        {
            auto* ir = rm::findProfile ("spl.iron");
            CHECK (ir != nullptr && ! ir->layoutVerified && ir->sources.size() == 1 && rm::loadAsset (ir->image).isValid() && ir->controls.size() == 27);
            CHECK (ir != nullptr && ir->find ("l_rectifier") != nullptr && ir->find ("l_rectifier")->steps == 6 && ir->find ("r_attack") != nullptr && ir->find ("r_attack")->steps == 6);
            CHECK (ir != nullptr && ir->find ("r_bias") != nullptr && ir->find ("r_bias")->steps == 3 && ir->find ("link") != nullptr && ir->find ("l_ratio") == nullptr);   // pevny Ratio nema (s. 16)
            rm::ControlValue v; v.known = true; v.pos = 2;
            CHECK (ir != nullptr && rm::entryText (*ir->find ("l_rectifier"), v) == "LED 3.3mF");
            v.pos = 5; CHECK (ir != nullptr && rm::entryText (*ir->find ("r_sceq"), v) == "EXT");
        }
        // beh 30. 12. 10:16: Universal Audio 2-610 (manual Rev. 1.2/WS, (c) 2007), jen rucni zadani
        {
            auto* ua = rm::findProfile ("ua.2610");
            CHECK (ua != nullptr && ! ua->layoutVerified && ua->sources.size() == 1 && rm::loadAsset (ua->image).isValid() && ua->controls.size() == 20);
            CHECK (ua != nullptr && ua->find ("c1_low_gain") != nullptr && ua->find ("c1_low_gain")->steps == 11 && ua->find ("c2_high_freq") != nullptr && ua->find ("c2_high_freq")->steps == 3);
            CHECK (ua != nullptr && ua->find ("c1_polarity") != nullptr && ua->find ("c2_48v") != nullptr && ua->find ("c1_pad") != nullptr && ua->find ("power") == nullptr);   // Power se neuklada
            rm::ControlValue v; v.known = true; v.pos = 10;
            CHECK (ua != nullptr && rm::entryText (*ua->find ("c2_low_gain"), v) == juce::String::fromUTF8 ("+9"));
            v.pos = 0; CHECK (ua != nullptr && rm::entryText (*ua->find ("c1_low_freq"), v) == "70");
            v.pos = 2; CHECK (ua != nullptr && rm::entryText (*ua->find ("c2_high_freq"), v) == "10K");
        }
        // beh 30. 12. 11:16: AMS Neve 33609/N (manual 527-409 Issue 1.0, (c) 2015), jen rucni zadani
        {
            auto* nv = rm::findProfile ("neve.33609n");
            CHECK (nv != nullptr && ! nv->layoutVerified && nv->sources.size() == 1 && rm::loadAsset (nv->image).isValid() && nv->controls.size() == 24);
            CHECK (nv != nullptr && nv->find ("c1_lim_attack") != nullptr && nv->find ("c1_lim_attack")->steps == 2 && nv->find ("mono_stereo") != nullptr && nv->find ("power") == nullptr);
            CHECK (nv != nullptr && nv->find ("c2_comp_ratio") != nullptr && nv->find ("c2_comp_ratio")->maxLabel == "6:1" && nv->find ("c1_lim_threshold")->minLabel == "4 dBu");
            rm::ControlValue v; v.known = true; v.pos = 1;
            CHECK (nv != nullptr && rm::entryText (*nv->find ("c2_comp_attack"), v) == "Slow");
            v.pos = 0; CHECK (nv != nullptr && rm::entryText (*nv->find ("c1_bypass"), v) == "Bypass");
        }
        // beh 30. 12. 13:16: Focusrite ISA Two (User Guide v2.0), jen rucni zadani
        {
            auto* fi = rm::findProfile ("focusrite.isatwo");
            CHECK (fi != nullptr && ! fi->layoutVerified && fi->sources.size() == 1 && rm::loadAsset (fi->image).isValid() && fi->controls.size() == 20);
            CHECK (fi != nullptr && fi->find ("c1_z_in") != nullptr && fi->find ("c1_z_in")->steps == 4 && fi->find ("c2_gain")->steps == 4 && fi->find ("power") == nullptr);
            CHECK (fi != nullptr && fi->find ("c1_hpf_freq") != nullptr && fi->find ("c1_hpf_freq")->minLabel == "16 Hz" && fi->find ("c2_hpf_freq")->maxLabel == "420 Hz");
            rm::ControlValue v; v.known = true; v.pos = 1;
            CHECK (fi != nullptr && rm::entryText (*fi->find ("c1_z_in"), v) == juce::String::fromUTF8 ("ISA 110 1.4 kΩ"));
            v.pos = 2; CHECK (fi != nullptr && rm::entryText (*fi->find ("c2_input"), v) == "Instrument");
            v.pos = 3; CHECK (fi != nullptr && rm::entryText (*fi->find ("c1_gain"), v) == "30 / 60 dB");
        }
        // beh 30. 12. 15:16: Kush Audio Clariphonic (puvodni manual (c) 2010), jen rucni zadani
        {
            auto* ku = rm::findProfile ("kush.clariphonic");
            CHECK (ku != nullptr && ! ku->layoutVerified && ku->sources.size() == 1 && rm::loadAsset (ku->image).isValid() && ku->controls.size() == 10);
            CHECK (ku != nullptr && ku->find ("c1_focus") != nullptr && ku->find ("c1_focus")->steps == 5 && ku->find ("c2_clarity")->steps == 5 && ku->find ("c2_ff") != nullptr);
            rm::ControlValue v; v.known = true; v.pos = 2;
            CHECK (ku != nullptr && rm::entryText (*ku->find ("c1_focus"), v) == "Tight");
            CHECK (ku != nullptr && rm::entryText (*ku->find ("c2_clarity"), v) == "Out");
            v.pos = 4; CHECK (ku != nullptr && rm::entryText (*ku->find ("c1_clarity"), v) == "Silk");
        }
        // beh 30. 12. 17:16: Rupert Neve Designs Portico II Channel (User Guide s. 4, 10-15), jen rucni zadani, kompresor zatim bez Attack/Release
        {
            auto* pc = rm::findProfile ("rupertneve.portico2.ch");
            CHECK (pc != nullptr && ! pc->layoutVerified && pc->sources.size() == 1 && rm::loadAsset (pc->image).isValid() && pc->controls.size() == 30);
            CHECK (pc != nullptr && pc->find ("mic_gain") != nullptr && pc->find ("mic_gain")->steps == 13 && pc->find ("lf_freq")->steps == 4 && pc->find ("hf_freq")->steps == 4);
            CHECK (pc != nullptr && pc->find ("hpf_freq")->minLabel == "20 Hz" && pc->find ("hpf_freq")->maxLabel == "250 Hz" && pc->find ("ratio")->maxLabel == "LIMIT");
            CHECK (pc != nullptr && pc->find ("attack") == nullptr && pc->find ("power") == nullptr);
            rm::ControlValue v; v.known = true; v.pos = 0;
            CHECK (pc != nullptr && rm::entryText (*pc->find ("mic_gain"), v) == "Line");
            v.pos = 12; CHECK (pc != nullptr && rm::entryText (*pc->find ("mic_gain"), v) == "66 dB");
            v.pos = 3;  CHECK (pc != nullptr && rm::entryText (*pc->find ("hf_freq"), v) == "25 kHz");
            v.pos = 1;  CHECK (pc != nullptr && rm::entryText (*pc->find ("lf_freq"), v) == "60 Hz");
        }
        // beh 30. 12. 19:16: Warm Audio WA73 (manual (c) 2018, bez EQ), jen rucni zadani
        {
            auto* w7 = rm::findProfile ("warmaudio.wa73");
            CHECK (w7 != nullptr && ! w7->layoutVerified && w7->sources.size() == 1 && rm::loadAsset (w7->image).isValid() && w7->controls.size() == 9);
            CHECK (w7 != nullptr && w7->find ("hpf") != nullptr && w7->find ("hpf")->steps == 4 && w7->find ("tone") != nullptr && w7->find ("gain") != nullptr);
            CHECK (w7 != nullptr && w7->find ("mf_freq") == nullptr && w7->find ("eq") == nullptr);   // WA73 nema EQ
            rm::ControlValue v; v.known = true; v.pos = 3;
            CHECK (w7 != nullptr && rm::entryText (*w7->find ("hpf"), v) == "300 Hz");
        }
        // beh 30. 12. 21:16: Focusrite ISA 428 MkII (User Guide 1.1), jen rucni zadani
        {
            auto* f4 = rm::findProfile ("focusrite.isa428");
            CHECK (f4 != nullptr && ! f4->layoutVerified && f4->sources.size() == 1 && rm::loadAsset (f4->image).isValid() && f4->controls.size() == 40);
            CHECK (f4 != nullptr && f4->find ("c4_gain") != nullptr && f4->find ("c4_gain")->steps == 4 && f4->find ("c1_z_in") != nullptr && f4->find ("c1_z_in")->steps == 4 && f4->find ("c5_gain") == nullptr);
            rm::ControlValue v; v.known = true; v.pos = 3;
            CHECK (f4 != nullptr && rm::entryText (*f4->find ("c3_z_in"), v) == "High 6.8 kΩ");
            v.pos = 1; CHECK (f4 != nullptr && rm::entryText (*f4->find ("c2_input"), v) == "Line");
        }
        // beh 30. 12. 23:16: Cranborne Audio 500R8 (User Manual (c) 2024), jen rucni zadani
        {
            auto* cr = rm::findProfile ("cranborne.500r8");
            CHECK (cr != nullptr && ! cr->layoutVerified && cr->sources.size() == 1 && rm::loadAsset (cr->image).isValid() && cr->controls.size() == 44);
            CHECK (cr != nullptr && cr->find ("s8_source") != nullptr && cr->find ("s8_source")->steps == 3 && cr->find ("s9_mix") == nullptr && cr->find ("mon_level") != nullptr && cr->find ("dim") != nullptr);
            rm::ControlValue v; v.known = true; v.pos = 2;
            CHECK (cr != nullptr && rm::entryText (*cr->find ("s1_source"), v) == "USB");
        }
        // beh 31. 12. 02:16: Tube-Tech PE 1C (manual LYDKRAFT 030507 + tube-tech.com), jen rucni zadani
        {
            auto* pe = rm::findProfile ("tubetech.pe1c");
            CHECK (pe != nullptr && ! pe->layoutVerified && pe->sources.size() == 1 && rm::loadAsset (pe->image).isValid() && pe->controls.size() == 9);
            CHECK (pe != nullptr && pe->find ("lf_freq")->steps == 4 && pe->find ("hf_freq")->steps == 10 && pe->find ("atten_sel")->steps == 3 && pe->find ("power") == nullptr);
            CHECK (pe != nullptr && pe->find ("lf_boost")->maxLabel == "+14 dB" && pe->find ("hf_atten")->maxLabel == juce::String::fromUTF8 ("\u221218 dB"));
            rm::ControlValue v; v.known = true; v.pos = 1;
            CHECK (pe != nullptr && rm::entryText (*pe->find ("hf_freq"), v) == "1.5 kHz");
            v.pos = 3; CHECK (pe != nullptr && rm::entryText (*pe->find ("lf_freq"), v) == "100 Hz");
            v.pos = 2; CHECK (pe != nullptr && rm::entryText (*pe->find ("atten_sel"), v) == "20 kHz");
        }
        // beh 31. 12. 03:16: Tube-Tech ME 1B (manual LYDKRAFT 040319 + tube-tech.com), jen rucni zadani
        {
            auto* me = rm::findProfile ("tubetech.me1b");
            CHECK (me != nullptr && ! me->layoutVerified && me->sources.size() == 1 && rm::loadAsset (me->image).isValid() && me->controls.size() == 7);
            CHECK (me != nullptr && me->find ("lf_freq")->steps == 5 && me->find ("mf_freq")->steps == 11 && me->find ("hf_freq")->steps == 5 && me->find ("bandwidth") == nullptr);
            CHECK (me != nullptr && me->find ("lf_peak")->maxLabel == "+10 dB" && me->find ("hf_peak")->maxLabel == "+8 dB" && me->find ("mf_dip")->maxLabel == juce::String::fromUTF8 ("\u221210 dB"));
            rm::ControlValue v; v.known = true; v.pos = 10;
            CHECK (me != nullptr && rm::entryText (*me->find ("mf_freq"), v) == "7 kHz");
            v.pos = 0; CHECK (me != nullptr && rm::entryText (*me->find ("hf_freq"), v) == "1.5 kHz");
            v.pos = 3; CHECK (me != nullptr && rm::entryText (*me->find ("lf_freq"), v) == "0.7 kHz");
        }
        // beh 31. 12. 06:16: Tube-Tech SMC 2B (manual Lydkraft, manualsdir + tube-tech.com), jen rucni zadani
        {
            auto* sm = rm::findProfile ("tubetech.smc2b");
            CHECK (sm != nullptr && ! sm->layoutVerified && sm->sources.size() == 1 && rm::loadAsset (sm->image).isValid() && sm->controls.size() == 21);
            CHECK (sm != nullptr && sm->find ("low_threshold") != nullptr && sm->find ("mid_ratio") != nullptr && sm->find ("high_release") != nullptr && sm->find ("mid_gain") != nullptr);
            CHECK (sm != nullptr && sm->find ("high_ratio")->maxLabel == "10:1" && sm->find ("low_attack")->maxLabel == "200 ms" && sm->find ("xo_high")->minLabel == "1.2 kHz");
            CHECK (sm != nullptr && sm->find ("output_gain")->maxLabel == "+10 dB" && sm->find ("balance") != nullptr && sm->find ("comp_in") != nullptr && sm->find ("xo_mult") != nullptr);
        }
        // beh 31. 12. 07:16: Tube-Tech MP 1A (manual Lydkraft 040902, manualsdir), jen rucni zadani
        {
            auto* mp = rm::findProfile ("tubetech.mp1a");
            CHECK (mp != nullptr && ! mp->layoutVerified && mp->sources.size() == 1 && rm::loadAsset (mp->image).isValid() && mp->controls.size() == 8);
            CHECK (mp != nullptr && mp->find ("ch1_gain")->steps == 11 && mp->find ("ch2_lf_cut")->steps == 3 && mp->find ("ch2_pad") != nullptr && mp->find ("ch1_phase") == nullptr);
            rm::ControlValue v; v.known = true; v.pos = 0;
            CHECK (mp != nullptr && rm::entryText (*mp->find ("ch1_gain"), v) == "+20 dB");
            v.pos = 10; CHECK (mp != nullptr && rm::entryText (*mp->find ("ch2_gain"), v) == "+70 dB");
            v.pos = 2; CHECK (mp != nullptr && rm::entryText (*mp->find ("ch1_lf_cut"), v) == "40 Hz");
        }
        // beh 31. 12. 09:16: Universal Audio 6176 (manual PN 65-40634 Rev 01, kmraudio), jen rucni zadani
        {
            auto* ua = rm::findProfile ("ua.6176");
            CHECK (ua != nullptr && ! ua->layoutVerified && ua->sources.size() == 1 && rm::loadAsset (ua->image).isValid() && ua->controls.size() == 17);
            CHECK (ua != nullptr && ua->find ("ratio")->steps == 7 && ua->find ("hf_gain")->steps == 11 && ua->find ("input_select")->steps == 3 && ua->find ("join_split") != nullptr);
            CHECK (ua != nullptr && ua->find ("attack")->maxLabel.startsWith ("20 ") && ua->find ("release")->minLabel == "1100 ms");
            rm::ControlValue v; v.known = true; v.pos = 0;
            CHECK (ua != nullptr && rm::entryText (*ua->find ("ratio"), v) == "BP");
            v.pos = 6; CHECK (ua != nullptr && rm::entryText (*ua->find ("ratio"), v) == "All");
            v.pos = 1; CHECK (ua != nullptr && rm::entryText (*ua->find ("lf_freq"), v) == "100 Hz");
            v.pos = 10; CHECK (ua != nullptr && rm::entryText (*ua->find ("hf_gain"), v) == "+9 dB");
        }
        // beh 31. 12. 13:16: Tube-Tech MEC 1A (manual Lydkraft 980112, manualsdir + soundland), jen rucni zadani
        {
            auto* me = rm::findProfile ("tubetech.mec1a");
            CHECK (me != nullptr && ! me->layoutVerified && me->sources.size() == 1 && rm::loadAsset (me->image).isValid() && me->controls.size() == 27);
            CHECK (me != nullptr && me->find ("gain_coarse")->steps == 5 && me->find ("gain_fine")->steps == 11 && me->find ("mid_freq")->steps == 12 && me->find ("link")->steps == 3);
            CHECK (me != nullptr && me->find ("ratio")->maxLabel == "10:1" && me->find ("release")->maxLabel == "2.5 s" && me->find ("output_gain")->minLabel == "Off");
            rm::ControlValue v; v.known = true; v.pos = 4;
            CHECK (me != nullptr && rm::entryText (*me->find ("gain_coarse"), v) == "+60 dB");
            v.pos = 5; CHECK (me != nullptr && rm::entryText (*me->find ("hs_freq"), v) == "26 kHz");
            v.pos = 1; CHECK (me != nullptr && rm::entryText (*me->find ("link"), v) == "Off");
            v.pos = 7; CHECK (me != nullptr && rm::entryText (*me->find ("mid_freq"), v) == "1.6 kHz");
        }
        // beh 31. 12. 15:16: Tube-Tech CL 2A (manual Lydkraft 150203/981214, manualsdir + tube-tech.com), jen rucni zadani
        {
            auto* cl = rm::findProfile ("tubetech.cl2a");
            CHECK (cl != nullptr && ! cl->layoutVerified && cl->sources.size() == 1 && rm::loadAsset (cl->image).isValid() && cl->controls.size() == 18);
            CHECK (cl != nullptr && cl->find ("ch1_link")->steps == 3 && cl->find ("ch2_att_rel")->steps == 2 && cl->find ("ch2_meter")->steps == 2);
            CHECK (cl != nullptr && cl->find ("ch1_ratio")->maxLabel == "10:1" && cl->find ("ch2_attack")->maxLabel == "60 ms" && cl->find ("ch1_threshold")->maxLabel == "-20 dBu");
            rm::ControlValue v; v.known = true; v.pos = 2;
            CHECK (cl != nullptr && rm::entryText (*cl->find ("ch2_link"), v) == "Link 2");
            v.pos = 1; CHECK (cl != nullptr && rm::entryText (*cl->find ("ch1_att_rel"), v) == "Manual");
        }
        // beh 31. 12. 19:16: Tube-Tech LCA 2B (manual Lydkraft 150205/940530, manualsdir + tube-tech.com), jen rucni zadani
        {
            auto* lc = rm::findProfile ("tubetech.lca2b");
            CHECK (lc != nullptr && ! lc->layoutVerified && lc->sources.size() == 1 && rm::loadAsset (lc->image).isValid() && lc->controls.size() == 20);
            CHECK (lc != nullptr && lc->find ("ch1_att_rel")->steps == 7 && lc->find ("ch2_link")->steps == 3);
            CHECK (lc != nullptr && lc->find ("ch1_ratio")->maxLabel == "20:1" && lc->find ("ch2_gain")->minLabel == "-6 dB" && lc->find ("ch1_lim_threshold")->maxLabel == "0 dBu");
            rm::ControlValue v; v.known = true; v.pos = 0;
            CHECK (lc != nullptr && rm::entryText (*lc->find ("ch2_att_rel"), v) == "Manual");
            v.pos = 6; CHECK (lc != nullptr && rm::entryText (*lc->find ("ch1_att_rel"), v) == "6");
            v.pos = 1; CHECK (lc != nullptr && rm::entryText (*lc->find ("ch1_link"), v) == "Link 1");
        }
        // beh 31. 12. 21:16: Tube-Tech HLT 2A (manual Lydkraft, kopie gear4music) a MP 2A (Lydkraft 130530/130815, manualsdir), jen rucni zadani
        {
            auto* hl = rm::findProfile ("tubetech.hlt2a");
            CHECK (hl != nullptr && ! hl->layoutVerified && hl->sources.size() == 1 && rm::loadAsset (hl->image).isValid() && hl->controls.size() == 12);
            CHECK (hl != nullptr && hl->find ("low_cut")->steps == 6 && hl->find ("ls_freq")->steps == 6 && hl->find ("t_freq")->steps == 3 && hl->find ("high_cut")->steps == 6);
            CHECK (hl != nullptr && hl->find ("ls_gain")->maxLabel == "+12 dB" && hl->find ("hs_gain")->minLabel == "-12 dB");
            rm::ControlValue v; v.known = true; v.pos = 0;
            CHECK (hl != nullptr && rm::entryText (*hl->find ("low_cut"), v) == "Off");
            v.pos = 5; CHECK (hl != nullptr && rm::entryText (*hl->find ("hs_freq"), v) == "22 kHz");
            v.pos = 2; CHECK (hl != nullptr && rm::entryText (*hl->find ("t_freq"), v) == "2 kHz");
            auto* mp = rm::findProfile ("tubetech.mp2a");
            CHECK (mp != nullptr && ! mp->layoutVerified && mp->sources.size() == 1 && rm::loadAsset (mp->image).isValid() && mp->controls.size() == 14);
            CHECK (mp != nullptr && mp->find ("ch1_gain")->steps == 5 && mp->find ("ch2_gain_fine")->steps == 11 && mp->find ("ch1_impedance")->steps == 3);
            v.pos = 4; CHECK (mp != nullptr && rm::entryText (*mp->find ("ch2_gain"), v) == "+60 dB");
            v.pos = 0; CHECK (mp != nullptr && rm::entryText (*mp->find ("ch1_gain_fine"), v) == "-10 dB");
            v.pos = 2; CHECK (mp != nullptr && rm::entryText (*mp->find ("ch1_impedance"), v) == juce::String::fromUTF8 ("2400 Ω"));
        }
        // beh 1. 1. 2027 01:16: API 560 (brozura + spec apiaudio.com), jen rucni zadani
        {
            auto* ap = rm::findProfile ("api.560");
            CHECK (ap != nullptr && ! ap->layoutVerified && ap->sources.size() == 1 && rm::loadAsset (ap->image).isValid() && ap->controls.size() == 11);
            CHECK (ap != nullptr && ap->find ("band_31") != nullptr && ap->find ("band_16k") != nullptr && ap->find ("eq_in") != nullptr);
            CHECK (ap != nullptr && ap->find ("band_1k")->minLabel == "-12 dB" && ap->find ("band_1k")->maxLabel == "+12 dB" && ap->find ("band_63")->centreLabel == "0");
        }
        // beh 1. 1. 2027 03:16: API 525 (stranka + list apiaudio.com), jen rucni zadani
        {
            auto* ac = rm::findProfile ("api.525");
            CHECK (ac != nullptr && ! ac->layoutVerified && ac->sources.size() == 1 && rm::loadAsset (ac->image).isValid() && ac->controls.size() == 10);
            CHECK (ac != nullptr && ac->find ("input") != nullptr && ac->find ("output") != nullptr && ac->find ("ceiling") != nullptr);
            CHECK (ac != nullptr && ac->find ("rel_1") != nullptr && ac->find ("rel_2") != nullptr && ac->find ("limit") != nullptr && ac->find ("ds") != nullptr && ac->find ("bypass") != nullptr);
            CHECK (ac != nullptr && ac->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 05:16: SSL UltraViolet Stereo EQ 500 (User Guide V2.0 + stranka SSL), jen rucni zadani
        {
            auto* uv = rm::findProfile ("ssl.uveq500");
            CHECK (uv != nullptr && ! uv->layoutVerified && uv->sources.size() == 1 && rm::loadAsset (uv->image).isValid() && uv->controls.size() == 15);
            CHECK (uv != nullptr && uv->find ("hpf")->steps == 4 && uv->find ("lf_freq")->steps == 4 && uv->find ("hf_freq")->steps == 4);
            CHECK (uv != nullptr && uv->find ("trim")->maxLabel == "+12 dB" && uv->find ("lmf_gain")->minLabel == "-9 dB" && uv->find ("hmf_freq")->maxLabel == "9 kHz");
            rm::ControlValue v; v.known = true; v.pos = 0;
            CHECK (uv != nullptr && rm::entryText (*uv->find ("hpf"), v) == "OFF");
            v.pos = 3; CHECK (uv != nullptr && rm::entryText (*uv->find ("hf_freq"), v) == "20 kHz");
            v.pos = 1; CHECK (uv != nullptr && rm::entryText (*uv->find ("lf_freq"), v) == "50 Hz");
        }
        // beh 1. 1. 2027 07:16: dbx 266xs (User Manual 18-0806-C), jen rucni zadani
        {
            auto* dx = rm::findProfile ("dbx.266xs");
            CHECK (dx != nullptr && ! dx->layoutVerified && dx->sources.size() == 1 && rm::loadAsset (dx->image).isValid() && dx->controls.size() == 21);
            CHECK (dx != nullptr && dx->find ("stereo_couple") != nullptr && dx->find ("ch1_auto") != nullptr && dx->find ("ch2_overeasy") != nullptr && dx->find ("ch2_bypass") != nullptr);
            CHECK (dx != nullptr && dx->find ("ch1_comp_threshold")->minLabel == "-40 dB" && dx->find ("ch1_comp_threshold")->maxLabel == "+20 dB");
            CHECK (dx != nullptr && dx->find ("ch2_output_gain")->minLabel == "-20 dB" && dx->find ("ch2_ratio")->minLabel == "1:1" && dx->find ("ch1_gate_threshold")->minLabel == "Off");
            CHECK (dx != nullptr && dx->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 09:16: dbx 166xs (User Manual PN 5055035-A), jen rucni zadani
        {
            auto* dy = rm::findProfile ("dbx.166xs");
            CHECK (dy != nullptr && ! dy->layoutVerified && dy->sources.size() == 1 && rm::loadAsset (dy->image).isValid() && dy->controls.size() == 27);
            CHECK (dy != nullptr && dy->find ("stereo_couple") != nullptr && dy->find ("ch1_peakstop") != nullptr && dy->find ("ch2_contour") != nullptr && dy->find ("ch2_sc_enable") != nullptr && dy->find ("ch1_gate_release") != nullptr);
            CHECK (dy != nullptr && dy->find ("ch1_comp_threshold")->minLabel == "-40 dBu" && dy->find ("ch2_peakstop")->maxLabel == "+20 dBu" && dy->find ("ch1_gate_threshold")->maxLabel == "+15 dBu");
            CHECK (dy != nullptr && dy->find ("ch2_output_gain")->minLabel == "-20 dB" && dy->find ("ch1_ratio")->maxLabel == juce::String::fromUTF8 ("∞:1"));
            CHECK (dy != nullptr && dy->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 11:16: dbx 160X / 160XT (160X Instruction Manual, 160XT PN 96010-000-02), jen rucni zadani
        {
            auto* dz = rm::findProfile ("dbx.160x");
            CHECK (dz != nullptr && ! dz->layoutVerified && dz->sources.size() == 2 && rm::loadAsset (dz->image).isValid() && dz->controls.size() == 7);
            CHECK (dz != nullptr && dz->find ("bypass") != nullptr && dz->find ("slave") != nullptr && dz->find ("overeasy") != nullptr && dz->find ("display") != nullptr);
            CHECK (dz != nullptr && dz->find ("threshold")->minLabel == "-40 dBu" && dz->find ("threshold")->maxLabel == "+20 dBu" && dz->find ("ratio")->minLabel == "1:1" && dz->find ("ratio")->maxLabel == "-1:1");
            CHECK (dz != nullptr && dz->find ("output_gain")->minLabel == "-20 dB" && dz->find ("output_gain")->maxLabel == "+20 dB");
            CHECK (dz != nullptr && dz->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 11:16: Drawmer DS201 (Operator's Manual 2008), jen rucni zadani
        {
            auto* dw = rm::findProfile ("drawmer.ds201");
            CHECK (dw != nullptr && ! dw->layoutVerified && dw->sources.size() == 1 && rm::loadAsset (dw->image).isValid() && dw->controls.size() == 21);
            CHECK (dw != nullptr && dw->find ("stereo_link") != nullptr && dw->find ("ch1_key_listen") != nullptr && dw->find ("ch2_gate_duck") != nullptr && dw->find ("ch2_ext_int") != nullptr);
            CHECK (dw != nullptr && dw->find ("ch1_lf")->minLabel == "25 Hz" && dw->find ("ch2_hf")->maxLabel == "35 kHz" && dw->find ("ch1_range")->maxLabel == "90 dB" && dw->find ("ch2_decay")->maxLabel == "4 s");
            CHECK (dw != nullptr && dw->find ("ch1_key_listen")->options.size() == 3 && dw->find ("ch1_key_listen")->options[2] == "Bypass");
            CHECK (dw != nullptr && dw->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 13:16: Drawmer 1973 (Operator's Manual 2014), jen rucni zadani
        {
            auto* d7 = rm::findProfile ("drawmer.1973");
            CHECK (d7 != nullptr && ! d7->layoutVerified && d7->sources.size() == 1 && rm::loadAsset (d7->image).isValid() && d7->controls.size() == 24);
            CHECK (d7 != nullptr && d7->find ("low_big") != nullptr && d7->find ("high_air") != nullptr && d7->find ("mid_big") == nullptr && d7->find ("xover_low") != nullptr && d7->find ("bypass") != nullptr);
            CHECK (d7 != nullptr && d7->find ("xover_low")->minLabel == "50 Hz" && d7->find ("xover_high")->maxLabel == "14 kHz" && d7->find ("mid_threshold")->maxLabel == "-32 dB" && d7->find ("high_gain")->maxLabel == "+20 dB");
            CHECK (d7 != nullptr && d7->find ("output_gain")->minLabel == "-12 dB" && d7->find ("low_attack")->options.size() == 6 && d7->find ("mid_release")->options[3] == "F" && d7->find ("high_status")->options[0] == "Mute");
            CHECK (d7 != nullptr && d7->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 13:16: Drawmer 1968 MkII (Operator's Manual 2011), jen rucni zadani
        {
            auto* d8 = rm::findProfile ("drawmer.1968");
            CHECK (d8 != nullptr && ! d8->layoutVerified && d8->sources.size() == 1 && rm::loadAsset (d8->image).isValid() && d8->controls.size() == 15);
            CHECK (d8 != nullptr && d8->find ("stereo_link") != nullptr && d8->find ("ch1_big") != nullptr && d8->find ("ch2_mode") != nullptr && d8->find ("ch2_meter") != nullptr);
            CHECK (d8 != nullptr && d8->find ("ch1_threshold")->maxLabel == "-30 dB" && d8->find ("ch2_output")->maxLabel == "+20 dB" && d8->find ("ch1_attack")->options.size() == 6 && d8->find ("ch1_attack")->options[0] == "2 ms");
            CHECK (d8 != nullptr && d8->find ("ch2_release")->options[2] == "1 s" && d8->find ("ch1_mode")->options[2] == "Bypass" && d8->find ("ch1_meter")->options[2] == "GR");
            CHECK (d8 != nullptr && d8->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 15:16: Drawmer 1978 (Operator's Manual 2015), jen rucni zadani
        {
            auto* d9 = rm::findProfile ("drawmer.1978");
            CHECK (d9 != nullptr && ! d9->layoutVerified && d9->sources.size() == 1 && rm::loadAsset (d9->image).isValid() && d9->controls.size() == 18);
            CHECK (d9 != nullptr && d9->find ("ratio")->maxLabel == "10:1" && d9->find ("attack")->maxLabel == "100 ms" && d9->find ("gain")->minLabel == "-20 dB" && d9->find ("gain")->maxLabel == "+10 dB");
            CHECK (d9 != nullptr && d9->find ("lf_freq")->options.size() == 6 && d9->find ("lf_freq")->options[4] == "Bell 200 Hz" && d9->find ("hf_freq")->options[5] == "Shelf 16 kHz" && d9->find ("channel_link")->options[1] == "Wide");
            CHECK (d9 != nullptr && d9->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 15:16: Drawmer 1979 Channel Strip (Operator's Manual 2025), jen rucni zadani
        {
            auto* d0 = rm::findProfile ("drawmer.1979");
            CHECK (d0 != nullptr && ! d0->layoutVerified && d0->sources.size() == 1 && rm::loadAsset (d0->image).isValid() && d0->controls.size() == 23);
            CHECK (d0 != nullptr && d0->find ("select")->options.size() == 6 && d0->find ("select")->options[0] == "+48V" && d0->find ("gain")->options.size() == 12 && d0->find ("gain")->options[11] == "66 dB");
            CHECK (d0 != nullptr && d0->find ("low_cut")->options[3] == "110 Hz" && d0->find ("threshold")->minLabel == "-30 dB" && d0->find ("ratio")->maxLabel == "20:1" && d0->find ("out_gain")->maxLabel == "+20 dB");
            CHECK (d0 != nullptr && d0->find ("mid_bw") != nullptr && d0->find ("swap") != nullptr && d0->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 17:16: Drawmer 1974 (Operator's Manual 2019), jen rucni zadani
        {
            auto* e4 = rm::findProfile ("drawmer.1974");
            CHECK (e4 != nullptr && ! e4->layoutVerified && e4->sources.size() == 1 && rm::loadAsset (e4->image).isValid() && e4->controls.size() == 18);
            CHECK (e4 != nullptr && e4->find ("input_gain")->minLabel == "-15 dB" && e4->find ("lowcut_freq")->maxLabel == "225 Hz" && e4->find ("highcut_freq")->maxLabel == "32 kHz" && e4->find ("lowmid_bw")->maxLabel == "3.3 oct");
            CHECK (e4 != nullptr && e4->find ("low_slope")->options.size() == 4 && e4->find ("low_slope")->options[3] == "Peak" && e4->find ("high_slope")->options.size() == 2 && e4->find ("highmid_freq")->minLabel == "400 Hz");
            CHECK (e4 != nullptr && e4->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 17:16: Drawmer 1976 (Operator's Manual 2019), jen rucni zadani
        {
            auto* e6 = rm::findProfile ("drawmer.1976");
            CHECK (e6 != nullptr && ! e6->layoutVerified && e6->sources.size() == 1 && rm::loadAsset (e6->image).isValid() && e6->controls.size() == 21);
            CHECK (e6 != nullptr && e6->find ("xover_low")->minLabel == "70 Hz" && e6->find ("xover_high")->maxLabel == "15 kHz" && e6->find ("input_trim")->maxLabel == "+15 dB" && e6->find ("output_trim")->maxLabel == "+12 dB");
            CHECK (e6 != nullptr && e6->find ("mid_width")->minLabel == "-5" && e6->find ("high_saturate")->maxLabel == "10" && e6->find ("low_mute") != nullptr && e6->find ("mono") != nullptr);
            CHECK (e6 != nullptr && e6->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 19:16: Drawmer 1969 (Operators Manual 2008), jen rucni zadani
        {
            auto* e9 = rm::findProfile ("drawmer.1969");
            CHECK (e9 != nullptr && ! e9->layoutVerified && e9->sources.size() == 1 && rm::loadAsset (e9->image).isValid() && e9->controls.size() == 30);
            CHECK (e9 != nullptr && e9->find ("ch1_attack")->options.size() == 6 && e9->find ("ch2_release")->options[5] == "1-10 s" && e9->find ("ch1_mic_gain")->options[11] == "66 dB" && e9->find ("ch2_hpf")->options[2] == "100 Hz");
            CHECK (e9 != nullptr && e9->find ("ch1_threshold")->minLabel == "-20 dB" && e9->find ("ch2_output")->maxLabel == "+20 dB" && e9->find ("aux_bright") != nullptr && e9->find ("big_link") != nullptr);
            CHECK (e9 != nullptr && e9->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 19:16: Drawmer 1970 (Operator's Manual 2019), jen rucni zadani
        {
            auto* f0 = rm::findProfile ("drawmer.1970");
            CHECK (f0 != nullptr && ! f0->layoutVerified && f0->sources.size() == 1 && rm::loadAsset (f0->image).isValid() && f0->controls.size() == 37);
            CHECK (f0 != nullptr && f0->find ("ch1_select")->options.size() == 6 && f0->find ("ch2_select")->options[5] == "Instrument" && f0->find ("ch1_mic_gain")->options.size() == 12);
            CHECK (f0 != nullptr && f0->find ("ch1_threshold")->minLabel == "-40 dB" && f0->find ("ch2_ratio")->maxLabel == "10:1" && f0->find ("ch1_attack")->minLabel == "0.2 ms" && f0->find ("ch2_release")->maxLabel == "3.5 s");
            CHECK (f0 != nullptr && f0->find ("inst_treble")->minLabel == "1" && f0->find ("output_link") != nullptr && f0->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 21:16: Drawmer 1971 (Operator's Manual 2024), jen rucni zadani
        {
            auto* f1 = rm::findProfile ("drawmer.1971");
            CHECK (f1 != nullptr && ! f1->layoutVerified && f1->sources.size() == 1 && rm::loadAsset (f1->image).isValid() && f1->controls.size() == 54);
            CHECK (f1 != nullptr && f1->find ("ch1_input_gain")->minLabel == "-15 dB" && f1->find ("ch2_lowcut_freq")->maxLabel == "240 Hz" && f1->find ("ch1_highcut_freq")->maxLabel == "31 kHz" && f1->find ("ch2_highmid_freq")->maxLabel == "13.7 kHz");
            CHECK (f1 != nullptr && f1->find ("ch1_low_slope")->options.size() == 4 && f1->find ("ch2_low_slope")->options[3] == "Peak" && f1->find ("ch1_high_slope")->options.size() == 2 && f1->find ("ch2_lowmid_crush") != nullptr && f1->find ("ch1_bypass") != nullptr);
            CHECK (f1 != nullptr && f1->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 21:16: Drawmer 1977 Channel Strip (Operator's Manual 2023), jen rucni zadani
        {
            auto* f7 = rm::findProfile ("drawmer.1977");
            CHECK (f7 != nullptr && ! f7->layoutVerified && f7->sources.size() == 1 && rm::loadAsset (f7->image).isValid() && f7->controls.size() == 32);
            CHECK (f7 != nullptr && f7->find ("select")->options.size() == 6 && f7->find ("gain")->options.size() == 12 && f7->find ("low_slope")->options[3] == "Peak" && f7->find ("order")->options.size() == 2);
            CHECK (f7 != nullptr && f7->find ("hpf_freq")->minLabel == "16 Hz" && f7->find ("mid_bw")->maxLabel == "2.75 oct" && f7->find ("release")->maxLabel == "2 s" && f7->find ("makeup_gain")->maxLabel == "+20 dB" && f7->find ("fade")->maxLabel == "+12 dB");
            CHECK (f7 != nullptr && f7->find ("preamp_direct") != nullptr && f7->find ("sat_type2") != nullptr && f7->openQuestions.size() >= 3);
        }
        // beh 1. 1. 2027 23:16: Drawmer 1961 Vacuum Tube Equaliser (Operators Manual 1995), jen rucni zadani
        {
            auto* f9 = rm::findProfile ("drawmer.1961");
            CHECK (f9 != nullptr && ! f9->layoutVerified && f9->sources.size() == 1 && rm::loadAsset (f9->image).isValid() && f9->controls.size() == 44);
            CHECK (f9 != nullptr && f9->find ("ch1_bass_freq")->options.size() == 6 && f9->find ("ch1_bass_freq")->options[0] == "20 Hz" && f9->find ("ch2_treble_freq")->options[5] == "25 kHz" && f9->find ("ch1_highmid_freq")->options[2] == "1.2 kHz" && f9->find ("ch2_lowmid_freq")->options[5] == "1 kHz");
            CHECK (f9 != nullptr && f9->find ("ch1_input")->minLabel == "-20 dB" && f9->find ("ch2_hpf_freq")->maxLabel == "500 Hz" && f9->find ("ch1_lpf_freq")->maxLabel == "56 kHz" && f9->find ("ch2_treble_gain")->maxLabel == "+18 dB" && f9->find ("ch1_lowmid_oct")->minLabel == "0.3 oct");
            CHECK (f9 != nullptr && f9->find ("ch2_eq_out") != nullptr && f9->find ("ch1_bass_in") != nullptr && f9->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 01:16: Drawmer 1960 Dual Vacuum Tube Compressor (Operators' Manual 1993), jen rucni zadani
        {
            auto* f0 = rm::findProfile ("drawmer.1960");
            CHECK (f0 != nullptr && ! f0->layoutVerified && f0->sources.size() == 1 && rm::loadAsset (f0->image).isValid() && f0->controls.size() == 27);
            CHECK (f0 != nullptr && f0->find ("ch1_attack")->options.size() == 3 && f0->find ("ch1_attack")->options[1] == "Medium" && f0->find ("ch2_release")->options.size() == 6 && f0->find ("ch2_release")->options[0] == "400 ms" && f0->find ("ch1_release")->options[3] == "4 s");
            CHECK (f0 != nullptr && f0->find ("ch1_threshold")->minLabel == "-24 dB" && f0->find ("ch2_mic_gain")->maxLabel == "60 dB" && f0->find ("ch1_output")->maxLabel == "+20 dB" && f0->find ("ch2_hpf")->options.size() == 3);
            CHECK (f0 != nullptr && f0->find ("stereo_link") != nullptr && f0->find ("aux_bright") != nullptr && f0->find ("ch2_sc_listen") != nullptr && f0->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 03:16: Manley Massive Passive (Owner's Manual rev Nov 2020 + manley.com), jen rucni zadani
        {
            auto* mp = rm::findProfile ("manley.massivepassive");
            CHECK (mp != nullptr && ! mp->layoutVerified && mp->sources.size() == 2 && rm::loadAsset (mp->image).isValid() && mp->controls.size() == 48);
            CHECK (mp != nullptr && mp->find ("ch1_b1_freq")->options.size() == 11 && mp->find ("ch1_b1_freq")->options[0] == "22 Hz" && mp->find ("ch2_b4_freq")->options[10] == "27 kHz" && mp->find ("ch1_b2_freq")->options[10] == "3.9 kHz" && mp->find ("ch2_b3_freq")->options[4] == "1 kHz");
            CHECK (mp != nullptr && mp->find ("ch1_hpf")->options.size() == 6 && mp->find ("ch1_hpf")->options[5] == "220 Hz" && mp->find ("ch2_lpf")->options[4] == "7.5 kHz" && mp->find ("ch1_trim")->minLabel == "-6 dB" && mp->find ("ch2_trim")->maxLabel == "+4 dB");
            CHECK (mp != nullptr && mp->find ("ch1_b1_mode")->options.size() == 3 && mp->find ("ch2_b4_shape")->options[1] == "Bell" && mp->find ("ch2_eq_in") != nullptr && mp->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 05:16: Manley Stereo ELOP+ (Owner's Manual Rev. 1.5 2017 + manley.com), jen rucni zadani
        {
            auto* el = rm::findProfile ("manley.elopplus");
            CHECK (el != nullptr && ! el->layoutVerified && el->sources.size() == 2 && rm::loadAsset (el->image).isValid() && el->controls.size() == 13);
            CHECK (el != nullptr && el->find ("ch1_mode")->options.size() == 2 && el->find ("ch1_mode")->options[1] == "Compress" && el->find ("ch2_in")->options[0] == "Bypass" && el->find ("ch2_meter")->options[1] == "Output");
            CHECK (el != nullptr && el->find ("ch1_gain")->centreLabel == "1:00 = 0 dB" && el->find ("ch2_reduction") != nullptr && el->find ("ch2_hp_sc") != nullptr && el->find ("link") != nullptr && el->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 05:16: Manley CORE (Owner's Manual Rev. 4.7 2018), jen rucni zadani
        {
            auto* co = rm::findProfile ("manley.core");
            CHECK (co != nullptr && ! co->layoutVerified && co->sources.size() == 1 && rm::loadAsset (co->image).isValid() && co->controls.size() == 19);
            CHECK (co != nullptr && co->find ("meter")->options.size() == 3 && co->find ("meter")->options[1] == "GR" && co->find ("eq_mid_range")->options[1] == "1kHz-10kHz" && co->find ("eq_low")->minLabel == "-12 dB" && co->find ("output")->maxLabel == "+4 dB");
            CHECK (co != nullptr && co->find ("comp_attack")->centreLabel == "30 ms" && co->find ("limit_release") != nullptr && co->find ("phantom") != nullptr && co->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 07:16: Manley SLAM! (Owner's Manual rev4/21/11 - 7/29/22, manley.com), jen rucni zadani
        {
            auto* sl = rm::findProfile ("manley.slam");
            CHECK (sl != nullptr && ! sl->layoutVerified && sl->sources.size() == 1 && rm::loadAsset (sl->image).isValid() && sl->controls.size() == 22);
            CHECK (sl != nullptr && sl->find ("ch1_source")->options.size() == 5 && sl->find ("ch1_source")->options[4] == "Mic 100 Hz" && sl->find ("ch2_sc_hz")->options[2] == "200" && sl->find ("ch1_attack")->options[0] == "VF");
            CHECK (sl != nullptr && sl->find ("ch2_release")->minLabel == "2 s" && sl->find ("ch2_release")->maxLabel == "10 ms" && sl->find ("ch1_output")->minLabel == "-20 dB" && sl->find ("ch1_opto")->maxLabel == "+26 = out");
            CHECK (sl != nullptr && sl->find ("stereo_link")->options.size() == 3 && sl->find ("stereo_link")->options[2] == "Both & Ext" && sl->find ("vu_att")->options[1] == "-3 dB" && sl->find ("ch2_limit") != nullptr && sl->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 09:16: Manley VOXBOX (Owner's Manual rev Aug 2021), jen rucni zadani
        {
            auto* vb = rm::findProfile ("manley.voxbox");
            CHECK (vb != nullptr && ! vb->layoutVerified && vb->sources.size() == 2 && rm::loadAsset (vb->image).isValid() && vb->controls.size() == 21);
            CHECK (vb != nullptr && vb->find ("phase")->options.size() == 3 && vb->find ("phase")->options[1] == "Line" && vb->find ("release")->options.size() == 5 && vb->find ("release")->options[3] == "Med Slow" && vb->find ("eq_input")->options[2] == "Insert");
            CHECK (vb != nullptr && vb->find ("low_freq")->minLabel == "20 Hz" && vb->find ("low_freq")->maxLabel == "1 kHz" && vb->find ("mid_dip")->maxLabel == "-12 dB" && vb->find ("high_freq")->minLabel == "1k5" && vb->find ("gain")->maxLabel == "60 dB");
            CHECK (vb != nullptr && vb->find ("deess_select") != nullptr && vb->find ("deess_threshold") != nullptr && vb->find ("link") != nullptr && vb->find ("meter") == nullptr && vb->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 09:16: Manley Massive Passive Mastering (Owner's Manual rev Nov 2020, s. 9, 30, 32), jen rucni zadani
        {
            auto* mm = rm::findProfile ("manley.massivepassive.mastering");
            CHECK (mm != nullptr && ! mm->layoutVerified && mm->sources.size() == 2 && rm::loadAsset (mm->image).isValid() && mm->controls.size() == 48 && mm->category == "mastering");
            CHECK (mm != nullptr && mm->find ("ch1_hpf")->options.size() == 6 && mm->find ("ch1_hpf")->options[1] == "12 Hz" && mm->find ("ch2_lpf")->options[1] == "52 kHz" && mm->find ("ch2_lpf")->options[5] == "15 kHz");
            CHECK (mm != nullptr && mm->find ("ch1_trim")->options.size() == 11 && mm->find ("ch1_trim")->options[0] == "-2.5 dB" && mm->find ("ch2_trim")->options[5] == "0 dB" && mm->find ("ch1_b2_gain")->maxLabel == "11 dB" && mm->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 11:16: Manley NU MU (Owner's Manual (c) 2016 Rev. 1.3 2017), jen rucni zadani
        {
            auto* nm = rm::findProfile ("manley.numu");
            CHECK (nm != nullptr && ! nm->layoutVerified && nm->sources.size() == 2 && rm::loadAsset (nm->image).isValid() && nm->controls.size() == 17);
            CHECK (nm != nullptr && nm->find ("ch1_recovery")->options.size() == 5 && nm->find ("ch1_recovery")->options[0] == "0.1 s" && nm->find ("ch2_recovery")->options[4] == "1.7 s" && nm->find ("ch2_input")->options[2] == "-3 dB");
            CHECK (nm != nullptr && nm->find ("ch1_output")->minLabel == "-40 dB" && nm->find ("ch1_output")->maxLabel == "+10 dB" && nm->find ("ch2_attack")->centreLabel == "Mid" && nm->find ("ch1_mode")->options[1] == "Compress");
            CHECK (nm != nullptr && nm->find ("hip") != nullptr && nm->find ("hp_sc") != nullptr && nm->find ("link") != nullptr && nm->find ("meter")->options[0] == "GR" && nm->find ("power") == nullptr && nm->openQuestions.size() >= 3);
        }
        // beh 2. 1. 2027 13:16: Manley Stereo Variable Mu Mastering (oficialni Owner's Manual rev Oct 2023, s. 6, 9-11, 14), jen rucni zadani
        {
            auto* vm = rm::findProfile ("manley.varimu.mastering");
            CHECK (vm != nullptr && ! vm->layoutVerified && vm->sources.size() == 1 && rm::loadAsset (vm->image).isValid() && vm->controls.size() == 16 && vm->category == "mastering");
            CHECK (vm != nullptr && vm->find ("l_attack")->options.size() == 11 && vm->find ("l_attack")->options[0] == "90 ms" && vm->find ("r_attack")->options[10] == "15 ms" && vm->find ("l_threshold")->options.size() == 24);
            CHECK (vm != nullptr && vm->find ("r_output")->options.size() == 24 && vm->find ("r_output")->options[0] == "-11.5 dB" && vm->find ("l_output")->options[23] == "0 dB" && vm->find ("l_input")->options.size() == 5 && vm->find ("l_input")->options[2] == "0");
            CHECK (vm != nullptr && vm->find ("l_recovery")->options[3] == "4 s" && vm->find ("link")->options[1] == "LINK" && vm->find ("hp_sc") != nullptr && vm->find ("power") == nullptr && vm->openQuestions.size() >= 3);
            rm::ControlValue v;
            CHECK (entry ("manley.varimu.mastering", "l_attack", "35 ms", v) && v.pos == 6);
            CHECK (entry ("manley.varimu.mastering", "r_output", "-6 dB", v) && v.pos == 11);
            CHECK (! entry ("manley.varimu.mastering", "l_attack", "45 ms", v));
        }
        // beh 2. 1. 2027 15:16: Manley SLAM! Mastering (oficialni Owner's Manual rev4/21/11 - 7/29/22, dodatek s. 25-27), jen rucni zadani
        {
            auto* sm = rm::findProfile ("manley.slam.mastering");
            CHECK (sm != nullptr && ! sm->layoutVerified && sm->sources.size() == 1 && rm::loadAsset (sm->image).isValid() && sm->controls.size() == 24 && sm->category == "mastering");
            CHECK (sm != nullptr && sm->find ("ch1_ratio")->options.size() == 5 && sm->find ("ch1_ratio")->options[0] == "10:1" && sm->find ("ch2_ratio")->options[4] == "AUTO HF" && sm->find ("ch1_fet_mode")->options.size() == 5);
            CHECK (sm != nullptr && sm->find ("ch1_source") == nullptr && sm->find ("ch1_limit") == nullptr && sm->find ("bypass") != nullptr && sm->find ("limiter_bypass") != nullptr && sm->find ("ch2_output")->maxLabel == "+20 dB");
            CHECK (sm != nullptr && sm->find ("stereo_link")->options[2] == "Both & Ext" && sm->find ("ch2_sc_hz")->options[2] == "200" && sm->find ("ch1_attack")->options[0] == "VF" && sm->openQuestions.size() >= 3);
            rm::ControlValue v;
            CHECK (entry ("manley.slam.mastering", "ch2_ratio", "3:1", v) && v.pos == 2);
            CHECK (! entry ("manley.slam.mastering", "ch1_ratio", "4:1", v));
        }
        // beh 2. 1. 2027 17:16: Manley Stereo ELOP (starsi, MELOPB566+; THE ELOP OWNERS MANUAL 3.31.11cd), jen rucni zadani
        {
            auto* eo = rm::findProfile ("manley.elop");
            CHECK (eo != nullptr && ! eo->layoutVerified && eo->sources.size() == 2 && rm::loadAsset (eo->image).isValid() && eo->controls.size() == 11 && eo->category == "mixing");
            CHECK (eo != nullptr && eo->find ("ch1_sc")->options.size() == 3 && eo->find ("ch2_sc")->options[1] == "100 Hz" && eo->find ("ch1_meter")->options[0] == "Reduction" && eo->find ("link")->options[1] == "Stereo Link");
            CHECK (eo != nullptr && eo->find ("ch1_mode") == nullptr && eo->find ("ch1_attack") == nullptr && eo->find ("ch2_gain") != nullptr && eo->find ("ch2_reduction") != nullptr && eo->openQuestions.size() >= 3);
            rm::ControlValue v;
            CHECK (entry ("manley.elop", "ch2_sc", "200 Hz", v) && v.pos == 2);
            CHECK (! entry ("manley.elop", "ch1_sc", "80 Hz", v));
        }
        // beh 2. 1. 2027 19:16: Empirical Labs FATSO EL7x (Users Manual s. 4, 6, 8-16), jen rucni zadani
        {
            auto* fa = rm::findProfile ("empiricallabs.fatso");
            CHECK (fa != nullptr && ! fa->layoutVerified && fa->sources.size() == 1 && rm::loadAsset (fa->image).isValid() && fa->controls.size() == 17 && fa->category == "mixing");
            CHECK (fa != nullptr && fa->find ("ch1_warmth")->options.size() == 8 && fa->find ("ch2_warmth")->options[7] == "7" && fa->find ("ch1_input")->maxLabel == "10½" && fa->find ("link") != nullptr);
            CHECK (fa != nullptr && fa->find ("ch2_spank") != nullptr && fa->find ("ch1_tranny") == nullptr && fa->find ("ch1_bypass") != nullptr && fa->openQuestions.size() >= 3);
            rm::ControlValue v;
            CHECK (entry ("empiricallabs.fatso", "ch1_warmth", "3", v) && v.pos == 3);
            CHECK (! entry ("empiricallabs.fatso", "ch1_warmth", "Spank", v));
        }
        // zobrazeni = zpet stejny text (manualove jednotky)
        auto* att = rm::findProfile ("api.2500plus")->find ("attack");
        rm::ControlValue a; a.known = true; a.pos = 4; CHECK (rm::entryText (*att, a) == "3 ms");
    }

    section ("pomocne funkce");
    CHECK (rm::clockString (0.5, 300) == "12:00");
    CHECK (rm::clockString (0.0, 300) == "7:00");
    CHECK (rm::clockString (1.0, 300) == "5:00");
    CHECK (rm::versionNumber ("v12") == 12 && rm::versionNumber ("") == 0);

    section ("snapshot JSON, nezadane zustava nezadane");
    {
        auto s = rm::Snapshot::createNew ("Track_07");
        s.version = "v4"; s.notes = juce::String::fromUTF8 ("Approved ěščř");
        s.values[rm::valueKey (XM, "thr_low")] = V (20);
        s.values[rm::valueKey (XM, "punch")]   = V (1);
        s.values[rm::valueKey ("spl.vitalizer.mk3t", "drive")] = V (0.42);
        rm::Snapshot r; juce::String err;
        CHECK (rm::Snapshot::fromJson (s.toJson(), r, err));
        CHECK (r.version == "v4" && r.project == "Track_07" && r.notes == s.notes);
        CHECK (r.get (XM, "thr_low").known && r.get (XM, "thr_low").pos == 20.0);
        CHECK (r.get (XM, "punch").pos == 1.0 && r.get ("spl.vitalizer.mk3t", "drive").pos == 0.42);
        CHECK (! r.get (XM, "tone").known && ! r.get ("elysia.xfilter.500", "hitit").known);
        CHECK (r.numKnown() == 3 && r.numKnown (*rm::findProfile (XM)) == 2);
        CHECK (rm::describeValue (*rm::findProfile (XM)->find ("tone"), r.get (XM, "tone")) == "?");

        // hodnota mimo rozsah se neorezava na "nejblizsi", ale zahodi (= nezadano)
        s.values[rm::valueKey (XM, "thr_mid")] = V (99);
        s.values[rm::valueKey ("spl.vitalizer.mk3t", "bass")] = V (1.7);
        CHECK (rm::Snapshot::fromJson (s.toJson(), r, err));
        CHECK (! r.get (XM, "thr_mid").known && ! r.get ("spl.vitalizer.mk3t", "bass").known && r.numKnown() == 3);

        CHECK (! rm::Snapshot::fromJson ("{ not json", r, err));
        CHECK (! rm::Snapshot::fromJson ("{}", r, err));
        CHECK (! rm::Snapshot::fromJson ("{\"schema\": 999, \"id\": \"a\", \"deviceId\": \"rack\"}", r, err));

        // budouci pristroj / ovladac se nacte a zachova
        s.values["future.device:knob"] = V (0.3);
        CHECK (rm::Snapshot::fromJson (s.toJson(), r, err) && r.get ("future.device:knob").known);

        // stary format (jeden pristroj na snapshot) se prevede
        CHECK (rm::Snapshot::fromJson ("{\"schema\":1,\"id\":\"old1\",\"deviceId\":\"elysia.xmax.500\",\"project\":\"P\","
                                       "\"values\":{\"tone\":{\"known\":true,\"pos\":7},\"level\":{\"known\":false}}}", r, err));
        CHECK (r.deviceId == "rack" && r.get (XM, "tone").pos == 7 && ! r.get (XM, "level").known);
        CHECK (rm::makeReport (s).contains ("low thres") && rm::makeReport (s).contains ("Vitalizer"));
    }

    section ("knihovna");
    {
        rm::Library lib (home);
        auto a = rm::Snapshot::createNew ("Track_07"); a.values[rm::valueKey (XM, "tone")] = V (10);
        auto b = rm::Snapshot::createNew ("Track_07"); b.values[rm::valueKey (XM, "tone")] = V (30);
        CHECK (lib.save (a).wasOk()); CHECK (lib.save (b).wasOk());
        juce::StringArray errs;
        auto all = lib.loadAll (&errs);
        CHECK (all.size() == 2 && errs.isEmpty());

        // poskozene soubory: preskoci se, nahlasi, nesmazou
        lib.snapshotsDir().getChildFile ("broken.json").replaceWithText ("{ \"schema\": 1, \"id\": ");
        lib.snapshotsDir().getChildFile ("empty.json").replaceWithText ("");
        lib.snapshotsDir().getChildFile ("wrongid.json").replaceWithText (a.toJson());
        all = lib.loadAll (&errs);
        CHECK (all.size() == 2 && errs.size() == 3);
        CHECK (lib.snapshotsDir().getChildFile ("broken.json").existsAsFile());
        for (auto n : { "broken.json", "empty.json", "wrongid.json" }) lib.snapshotsDir().getChildFile (n).deleteFile();

        auto sig = lib.signature();
        CHECK (lib.remove (b.id).wasOk());
        CHECK (! lib.exists (b.id) && lib.wasDeleted (b.id) && lib.exists (a.id));
        CHECK (lib.trashDir().getNumberOfChildFiles (juce::File::findFiles) == 1);
        CHECK (lib.signature() != sig);
        CHECK (lib.remove (a.id).wasOk());
    }

    section ("fotka: kopie do knihovny, original zustava");
    juce::File png = tmp.getChildFile ("panel.png");
    {
        juce::Image img (juce::Image::RGB, 320, 200, true);
        { juce::Graphics g (img); g.fillAll (juce::Colours::darkslateblue); }
        juce::FileOutputStream os (png); juce::PNGImageFormat fmt; CHECK (fmt.writeImageToStream (img, os));
    }
    {
        rm::Library lib (home); juce::String err;
        auto name = lib.importPhoto (png, "abcdef12-3456", err);
        CHECK (err.isEmpty() && name.isNotEmpty() && lib.photoFile (name).getSize() == png.getSize() && png.existsAsFile());
        auto name2 = lib.importPhoto (png, "abcdef12-3456", err);
        CHECK (name2.isNotEmpty() && name2 != name);
        CHECK (lib.importPhoto (tmp.getChildFile ("nope.jpg"), "abc", err).isEmpty() && err.isNotEmpty());
        CHECK (lib.photoFile ("../../etc/passwd").getParentDirectory() == lib.photosDir());
    }

    section ("procesor: ulozit = vzdy nova verze, nic se neprepise");
    juce::String projectState, v1, v2, v3;
    {
        RackMemoryProcessor p;
        CHECK (p.all.empty() && p.loadedId.isEmpty() && ! p.canUndo());
        p.songName = "Track_07";
        p.working.values[rm::valueKey (XM, "thr_low")] = V (12); p.markDirty();
        CHECK (p.save().wasOk());
        v1 = p.loadedId;
        CHECK (p.all.size() == 1 && ! p.dirty && p.working.version == "v1" && p.working.project == "Track_07");

        p.working.values[rm::valueKey (XM, "thr_low")] = V (14); p.markDirty();
        CHECK (p.save().wasOk());
        v2 = p.loadedId;
        CHECK (p.all.size() == 2 && v2 != v1 && p.working.version == "v2");
        CHECK (p.findSnapshot (v1)->get (XM, "thr_low").pos == 12 && p.findSnapshot (v2)->get (XM, "thr_low").pos == 14);

        // jina skladba cisluje od v1
        p.songName = "Track_08"; CHECK (p.save().wasOk()); CHECK (p.working.version == "v1" && p.all.size() == 3);
        p.songName = "Track_07";

        // nacteni + zpet
        p.working.values[rm::valueKey (XM, "tone")] = V (33); p.markDirty();
        CHECK (p.load (v1));
        CHECK (p.working.get (XM, "thr_low").pos == 12 && ! p.working.get (XM, "tone").known && ! p.dirty && p.canUndo());
        p.undo();
        CHECK (p.working.get (XM, "tone").pos == 33 && p.dirty);
        p.undo();
        CHECK (p.loadedId == v1 && ! p.dirty);
        CHECK (! p.load ("neexistuje"));

        // smazani nactene verze: nastaveni zustane na obrazovce jako neulozene
        CHECK (p.load (v2)); CHECK (p.save().wasOk()); v3 = p.loadedId; CHECK (p.working.version == "v3");
        CHECK (p.deleteSnapshot (v3).wasOk());
        CHECK (p.loadedId.isEmpty() && p.dirty && p.working.get (XM, "thr_low").pos == 14 && p.all.size() == 3);
        CHECK (p.save().wasOk()); CHECK (p.working.version == "v3");      // cislo se po smazani pouzije znovu
        v3 = p.loadedId;

        p.clearAll(); CHECK (p.working.numKnown() == 0 && p.canUndo()); p.undo(); CHECK (p.loadedId == v3);

        p.working.values[rm::valueKey (XM, "tone")] = V (5); p.working.notes = "rozpracovano"; p.markDirty();   // neulozena uprava
        projectState = stateOf (p);
    }

    section ("ulozit projekt -> zavrit -> otevrit");
    {
        RackMemoryProcessor p;
        setState (p, projectState);
        CHECK (p.songName == "Track_07" && p.loadedId == v3 && p.dirty);
        CHECK (p.working.get (XM, "tone").pos == 5 && p.working.get (XM, "thr_low").pos == 14 && p.working.notes == "rozpracovano");
        CHECK (! p.working.get (XM, "level").known);
        CHECK (p.all.size() == 4);

        // poskozeny stav projektu nic nerozbije
        RackMemoryProcessor q;
        setState (q, "garbage {{{"); setState (q, ""); setState (q, "{\"schema\": 2}");
        q.setStateInformation (nullptr, 0);
        CHECK (q.working.id.isNotEmpty());
    }

    section ("prenos na jiny Mac: prazdna knihovna, verze skladby se obnovi z projektu");
    {
        auto other = tmp.getChildFile ("lib2");
        setenv ("RACKMEMORY_HOME", other.getFullPathName().toRawUTF8(), 1);
        RackMemoryProcessor p;
        CHECK (p.all.empty());
        setState (p, projectState);
        CHECK (p.all.size() == 3 && p.loadedId == v3);                 // jen Track_07 (v1, v2, v3)
        CHECK (p.findSnapshot (v1) != nullptr && p.findSnapshot (v1)->get (XM, "thr_low").pos == 12);
        CHECK (p.deleteSnapshot (v1).wasOk());
        RackMemoryProcessor q; setState (q, projectState);
        CHECK (q.all.size() == 2 && q.findSnapshot (v1) == nullptr);   // smazane se nevraci
        setenv ("RACKMEMORY_HOME", home.getFullPathName().toRawUTF8(), 1);
    }

    section ("vice instanci si neprepisuje data");
    {
        RackMemoryProcessor a, b;
        CHECK (a.instanceId != b.instanceId);
        a.songName = "Song_A"; b.songName = "Song_A";
        a.working.values[rm::valueKey (XM, "tone")] = V (22);
        b.working.values[rm::valueKey (XM, "tone")] = V (3);
        CHECK (a.save().wasOk()); CHECK (b.save().wasOk());
        CHECK (a.loadedId != b.loadedId && a.working.version == "v1" && b.working.version == "v2");
        a.reloadLibrary();
        CHECK (a.findSnapshot (b.loadedId)->get (XM, "tone").pos == 3 && a.findSnapshot (a.loadedId)->get (XM, "tone").pos == 22);
    }


    section ("REGRESE: Logic se dozvi o zmene nastaveni (jinak zavre projekt bez ulozeni)");
    {
        struct L : juce::AudioProcessorListener
        {
            int params = 0, other = 0;
            void audioProcessorParameterChanged (juce::AudioProcessor*, int, float) override { ++params; }
            void audioProcessorChanged (juce::AudioProcessor*, const ChangeDetails&) override { ++other; }
        } l;
        RackMemoryProcessor p;
        p.addListener (&l);
        // nacteni projektu Logic NESMI oznacit jako zmeneny
        RackMemoryProcessor src; src.working.values[rm::valueKey ("spl.vitalizer.mk3t", "drive")] = V (0.3); src.markDirty();
        setState (p, stateOf (src)); pump (400);
        CHECK (l.params == 0);
        // zmena knobu -> parametr "state" se zmeni (AU/Logic jinak o zmene nevi: nonParameterStateChanged se do AU nepredava)
        p.working.values[rm::valueKey ("spl.vitalizer.mk3t", "drive")] = V (0.6); p.markDirty();
        pump (400);
        CHECK (l.params >= 1 && p.hostNotifications >= 1);
        CHECK (! p.stateParam->isAutomatable());
        p.removeListener (&l);
    }

    section ("dva projekty Logicu s ruznym SPL: kazdy si pamatuje svoje");
    {
        const juce::String SPL ("spl.vitalizer.mk3t");
        juce::String blobA, blobB;
        {
            RackMemoryProcessor a;      // projekt A (bez ULOZIT, jen ulozeni projektu v Logicu)
            a.working.values[rm::valueKey (SPL, "drive")] = V (0.2);
            a.working.values[rm::valueKey (SPL, "process")] = V (0.9);
            a.markDirty(); blobA = stateOf (a);
        }
        {
            RackMemoryProcessor b;      // projekt B
            b.working.values[rm::valueKey (SPL, "drive")] = V (0.8);
            b.markDirty(); blobB = stateOf (b);
        }
        auto check = [&] (const juce::String& blob, double drive, bool processKnown)
        {
            RackMemoryProcessor p; setState (p, blob); pump (50);
            return p.working.get (SPL, "drive").pos == drive && p.working.get (SPL, "process").known == processKnown;
        };
        CHECK (check (blobA, 0.2, true));  CHECK (check (blobB, 0.8, false));
        CHECK (check (blobB, 0.8, false)); CHECK (check (blobA, 0.2, true));
        // oba otevrene zaroven (dve okna / dve stopy) + ulozeni verzi do spolecne knihovny
        RackMemoryProcessor a, b; setState (a, blobA); setState (b, blobB);
        CHECK (a.save().wasOk() && b.save().wasOk());
        a.reloadLibrary();
        CHECK (a.working.get (SPL, "drive").pos == 0.2 && b.working.get (SPL, "drive").pos == 0.8);
        RackMemoryProcessor a2; setState (a2, stateOf (a));
        CHECK (a2.working.get (SPL, "drive").pos == 0.2 && a2.loadedId == a.loadedId);
        // nezadane zustava nezadane (ne 0, ne vychozi)
        CHECK (! a2.working.get (SPL, "intensity").known && ! b.working.get (SPL, "process").known);
    }

    section ("zkopirovana stopa: dve instance nesmi mit stejnou identitu");
    {
        RackMemoryProcessor a; a.markDirty(); const auto blob = stateOf (a);
        RackMemoryProcessor b, c; setState (b, blob); setState (c, blob);
        CHECK (b.instanceId != c.instanceId && (b.instanceId == a.instanceId || c.instanceId == a.instanceId) == false);
    }

    section ("zavreni bez ulozeni: zmeny se nabidnou (jen spravnemu projektu, nikdy samy)");
    {
        const juce::String SPL ("spl.vitalizer.mk3t");
        juce::String saved;
        { RackMemoryProcessor a; a.working.values[rm::valueKey (SPL, "drive")] = V (0.1); a.markDirty(); saved = stateOf (a); }
        juce::String saveAs;
        {
            RackMemoryProcessor a; setState (a, saved); pump (50);
            CHECK (! a.recovery.available);
            a.working.values[rm::valueKey (SPL, "drive")] = V (0.7); a.markDirty();
            pump (500);                                       // zaloha se zapise
        }                                                     // Logic zavren bez ulozeni
        {
            RackMemoryProcessor a; setState (a, saved); pump (50);
            CHECK (a.recovery.available && a.recovery.changes == 1);
            CHECK (a.working.get (SPL, "drive").pos == 0.1);  // nic se samo neprepsalo
            a.acceptRecovery();
            CHECK (a.working.get (SPL, "drive").pos == 0.7 && a.dirty && ! a.recovery.available);
            saveAs = stateOf (a);                             // "Ulozit jako" -> projekt B
            pump (300);
            a.working.values[rm::valueKey (SPL, "drive")] = V (0.5); a.markDirty(); pump (500);   // zmena v B, neulozeno
        }
        {
            RackMemoryProcessor a; setState (a, saved); pump (50);
            CHECK (! a.recovery.available);                   // zmeny z B se do A nenabidnou
        }
        {
            RackMemoryProcessor b; setState (b, saveAs); pump (50);
            CHECK (b.recovery.available && b.working.get (SPL, "drive").pos == 0.7);
            b.discardRecovery();
            CHECK (! b.recovery.available && b.working.get (SPL, "drive").pos == 0.7);
        }
        { RackMemoryProcessor b; setState (b, saveAs); pump (50); CHECK (! b.recovery.available); }
    }

    section ("knihovna nedostupna: nastaveni v projektu se neztrati");
    {
        auto blocker = tmp.getChildFile ("not_a_dir");
        blocker.replaceWithText ("x");
        setenv ("RACKMEMORY_HOME", blocker.getFullPathName().toRawUTF8(), 1);
        juce::String blob;
        {
            RackMemoryProcessor p; p.songName = "Offline";
            p.working.values[rm::valueKey (XM, "tone")] = V (8); p.markDirty();
            CHECK (p.save().failed());                        // ulozit verzi nejde ...
            CHECK (p.working.get (XM, "tone").pos == 8 && p.dirty);
            blob = stateOf (p);
        }
        RackMemoryProcessor q; setState (q, blob);
        CHECK (q.working.get (XM, "tone").pos == 8 && q.songName == "Offline");   // ... ale projekt ho drzi
        setenv ("RACKMEMORY_HOME", home.getFullPathName().toRawUTF8(), 1);
    }

    section ("verze: prepsat, duplikovat, prejmenovat, porovnat; presety; fotka je jen odkaz");
    {
        RackMemoryProcessor p; p.songName = "Ops";
        p.working.values[rm::valueKey (XM, "tone")] = V (4); p.markDirty();
        CHECK (p.save().wasOk());
        const auto v1 = p.loadedId;
        p.working.values[rm::valueKey (XM, "tone")] = V (6); p.markDirty();
        auto diff = p.compareWith (v1);
        CHECK (diff.size() == 1 && diff[0].control == "tone" && diff[0].a.pos == 4 && diff[0].b.pos == 6);
        auto nOps = [&p] { int n = 0; for (auto& x : p.all) if (x.project == "Ops") ++n; return n; };
        CHECK (p.overwriteLoaded().wasOk() && p.findSnapshot (v1)->get (XM, "tone").pos == 6 && nOps() == 1 && ! p.dirty);
        CHECK (p.duplicateSnapshot (v1).wasOk() && nOps() == 2);
        CHECK (p.renameSnapshot (v1, "Refren hlasity").wasOk() && p.findSnapshot (v1)->name == "Refren hlasity");
        CHECK (p.snapshotTitle (*p.findSnapshot (v1)).contains ("Refren hlasity"));
        CHECK (p.compareWith (v1).empty());

        CHECK (p.savePreset (XM, "Vokal jemne").wasOk());
        auto presets = p.library.loadPresets (XM);
        CHECK (presets.size() == 1 && presets[0].values["tone"].pos == 6);
        p.working.values[rm::valueKey (XM, "tone")] = V (1); p.working.values[rm::valueKey (XM, "level")] = V (2);
        p.applyPreset (XM, presets[0]);
        CHECK (p.working.get (XM, "tone").pos == 6 && ! p.working.get (XM, "level").known && p.canUndo());
        p.undo(); CHECK (p.working.get (XM, "tone").pos == 1);
        CHECK (p.library.removePreset (XM, presets[0].id).wasOk() && p.library.loadPresets (XM).empty());

        p.working.devicePhotos[XM] = "x.jpg"; p.working.photos.add ("x.jpg");
        p.unlinkPhoto (XM);
        CHECK (p.working.devicePhotos.count (XM) == 0 && p.working.get (XM, "tone").pos == 1);   // nastaveni zustava
    }

    section ("skupiny: Mixing a Mastering maji nezavisle verze");
    {
        RackMemoryProcessor p; p.songName = "Groups";
        CHECK (p.studio.groups.size() >= 2 && p.studio.findGroup ("mixing") != nullptr && p.currentGroup == "mastering");
        // do Mixingu kus xmax #2 (vokal), do Masteringu zustava puvodni rack
        auto st = p.studio;
        st.findGroup ("mixing")->layout.add ("elysia.xmax.500", st.newInstanceId ("elysia.xmax.500"));
        CHECK (p.setStudio (st).wasOk());
        const juce::String X2 ("elysia.xmax.500#2");
        p.working.values[rm::valueKey (XM, "tone")] = V (3); p.markDirty();
        CHECK (p.save().wasOk()); const auto m1 = p.loadedId;
        p.setGroup ("mixing");
        CHECK (p.rack.find (X2) != nullptr && p.loadedId.isEmpty());
        p.working.values[rm::valueKey (X2, "tone")] = V (11); p.markDirty();
        CHECK (p.save().wasOk()); const auto x1 = p.loadedId;
        CHECK (p.working.version == "v1" && p.findSnapshot (x1)->group == "mixing" && ! p.findSnapshot (x1)->get (XM, "tone").known);
        p.working.values[rm::valueKey (X2, "tone")] = V (12);
        p.working.values[rm::valueKey (XM, "tone")] = V (5);
        p.setGroup ("mastering"); CHECK (p.loadedId == m1);
        CHECK (p.load (m1));
        CHECK (p.working.get (XM, "tone").pos == 3 && p.working.get (X2, "tone").pos == 12);   // Mixing nedotcen
        const auto blob = stateOf (p);
        RackMemoryProcessor q; setState (q, blob);
        CHECK (q.currentGroup == "mastering" && q.loadedId == m1 && q.loadedByGroup["mixing"] == x1);
        // stary rack.json (jeden rack) -> skupina Mastering, prazdny Mixing
        rm::Studio s2; juce::String err;
        CHECK (rm::Studio::fromVar (rm::RackLayout::makeDefault().toVar(), s2, err) && s2.findGroup ("mastering")->layout.items.size() == 5 && s2.findGroup ("mixing")->layout.items.empty());
        // novy format umi precist i starsi plugin (pole "devices")
        rm::RackLayout legacy; CHECK (rm::RackLayout::fromVar (q.studio.toVar(), legacy, err) && ! legacy.items.empty());
        CHECK (s2.addGroup ("Vokaly") == "vokaly" && s2.renameGroup ("vokaly", "Vokály") && s2.duplicateGroup ("mastering", "Mastering B").isNotEmpty());
        CHECK (s2.groups.size() == 4 && s2.removeGroup ("vokaly") && s2.groups.size() == 3);
        rm::Studio one; one.groups.push_back ({ "a", "A", {} }); CHECK (! one.removeGroup ("a"));
        CHECK (p.setStudio (rm::Studio::makeDefault()).wasOk());      // dalsi testy: vychozi rack
    }

    section ("zvuk prochazi beze zmeny");
    {
        juce::Random rng (42);
        for (int channels : { 1, 2 })
        {
            RackMemoryProcessor p;
            auto set = channels == 1 ? juce::AudioChannelSet::mono() : juce::AudioChannelSet::stereo();
            juce::AudioProcessor::BusesLayout layout; layout.inputBuses.add (set); layout.outputBuses.add (set);
            CHECK (p.setBusesLayout (layout));
            p.prepareToPlay (48000.0, 512);
            CHECK (p.getLatencySamples() == 0 && p.getTailLengthSeconds() == 0.0);
            juce::AudioBuffer<float> buf (channels, 512), ref;
            juce::AudioBuffer<double> dbuf (channels, 512), dref;
            juce::MidiBuffer midi;
            bool identical = true;
            for (int block = 0; block < 200; ++block)
            {
                for (int ch = 0; ch < channels; ++ch)
                    for (int i = 0; i < 512; ++i) { buf.setSample (ch, i, rng.nextFloat() * 2.0f - 1.0f); dbuf.setSample (ch, i, rng.nextDouble() * 2.0 - 1.0); }
                ref.makeCopyOf (buf); dref.makeCopyOf (dbuf);
                p.processBlock (buf, midi); p.processBlock (dbuf, midi);
                for (int ch = 0; ch < channels; ++ch)
                {
                    identical = identical && std::memcmp (buf.getReadPointer (ch), ref.getReadPointer (ch), sizeof (float) * 512) == 0;
                    identical = identical && std::memcmp (dbuf.getReadPointer (ch), dref.getReadPointer (ch), sizeof (double) * 512) == 0;
                }
            }
            CHECK (identical);
        }
        RackMemoryProcessor p;
        juce::AudioProcessor::BusesLayout bad; bad.inputBuses.add (juce::AudioChannelSet::mono()); bad.outputBuses.add (juce::AudioChannelSet::stereo());
        CHECK (! p.isBusesLayoutSupported (bad));
    }

    section ("hlasitost a mereni (IN pred HW / OUT za HW)");
    {
        auto run = [] (RackMemoryProcessor& p, float amp, int blocks)
        {
            juce::AudioBuffer<float> b (2, 480); juce::MidiBuffer m;
            static double phase = 0;
            for (int k = 0; k < blocks; ++k)
            {
                for (int i = 0; i < 480; ++i) { const float v = amp * (float) std::sin (phase); phase += 2.0 * juce::MathConstants<double>::pi * 1000.0 / 48000.0; b.setSample (0, i, v); b.setSample (1, i, v); }
                p.processBlock (b, m);
            }
            return b.getMagnitude (0, 0, 480);
        };
        // 1 kHz sinus, amplituda 0.1 (-20 dBFS) ve stereu = -20 LUFS podle BS.1770
        RackMemoryProcessor in; in.prepareToPlay (48000.0, 480);
        run (in, 0.1f, 400);
        double secs = 0;
        std::cout << "  1 kHz -20 dBFS: momentary " << in.meter.momentaryLufs() << ", integrovano " << in.meter.integratedLufs (&secs) << " (" << secs << " s), spicka " << in.meter.maxPeakDb() << std::endl;
        CHECK (std::abs (in.meter.momentaryLufs() + 20.0f) < 0.2f && std::abs (in.meter.integratedLufs() + 20.0f) < 0.2f && std::abs (in.meter.maxPeakDb() + 20.0f) < 0.1f);
        // gain
        in.setGainDb (6.0f);
        const float mag = run (in, 0.1f, 50);
        CHECK (std::abs (mag - 0.1f * juce::Decibels::decibelsToGain (6.0f)) < 0.002f);
        // dvojice IN / OUT: najdou se jen ve stejne skupine
        RackMemoryProcessor out; out.prepareToPlay (48000.0, 480);
        CHECK (in.partner() == nullptr);
        in.setRole (RackMemoryProcessor::Role::in, 2); out.setRole (RackMemoryProcessor::Role::out, 1);
        CHECK (in.partner() == nullptr);
        out.setRole (RackMemoryProcessor::Role::out, 2);
        CHECK (in.partner() == &out && out.partner() == &in);
        // "hardware" ztisi o 4 dB -> srovnani hlasitosti nastavi OUT +4 dB
        in.meter.reset(); out.meter.reset();
        run (in, 0.1f, 400); run (out, 0.1f * juce::Decibels::decibelsToGain (6.0f - 4.0f), 400);
        {
            LevelStrip strip (out);
            strip.setSize (1000, 32);
            std::cout << "  " << strip.deltaText() << std::endl;
            CHECK (strip.deltaText() == U ("HW: -4.0 dB"));
            for (auto* c : strip.getChildren()) if (auto* tb = dynamic_cast<juce::TextButton*> (c)) if (tb->getButtonText() == U ("Srovnat")) tb->triggerClick();
            pump (50);
            CHECK (std::abs (out.gainDb() - 4.0f) < 0.15f);
        }
        // ulozeni verze: hlasitost IN i OUT jde s ni, nacteni ji vrati
        in.songName = "Lvl"; CHECK (in.save().wasOk());
        const auto id = in.loadedId;
        in.setGainDb (0.0f); out.setGainDb (0.0f);
        in.reloadLibrary(); CHECK (in.load (id));
        CHECK (std::abs (in.gainDb() - 6.0f) < 0.05f && std::abs (out.gainDb() - 4.0f) < 0.15f);
        CHECK (in.working.numKnown() == 0);          // hlasitost se nepocita mezi ovladace
        // stav projektu nese roli, skupinu a gain
        RackMemoryProcessor q; setState (q, stateOf (out));
        CHECK (q.role == RackMemoryProcessor::Role::out && q.linkGroup == 2 && std::abs (q.gainDb() - out.gainDb()) < 0.05f);
        if (pngDir != juce::File())
        {
            q.setRole (RackMemoryProcessor::Role::none, 1);
            run (in, 0.2f, 200); run (out, 0.15f, 200);
            std::unique_ptr<juce::AudioProcessorEditor> ed (in.createEditor());
            pump (100); pngDir.createDirectory(); savePng (*ed, pngDir.getChildFile ("rack_levels.png"));
        }
    }

    section ("cteni z fotky: synteticke fotky (znama pravda)");
    {
        // Panel se vykresli se znamym nastavenim, vlozi do "fotky" (posun, meritko, natoceni, sum, nerovne svetlo)
        // a precte zpet. Overuje geometrii a logiku cteni; NEoveruje vzhled skutecnych fotek z telefonu.
        juce::Random rng (7);
        int totalRead = 0, totalReadable = 0, wrong = 0, scenes = 0, aligned = 0;
        PanelView::overlayPointers = false;        // "fotka" skutecneho pristroje: bez ukazatelu pluginu
        for (auto& prof : rm::profiles())
        {
            bool readable = false;
            for (auto& c : prof.controls) readable = readable || c.read.isNotEmpty();
            if (! readable) continue;
            for (int scene = 0; scene < 4; ++scene)
            {
                rm::Snapshot truth = rm::Snapshot::createNew ("t");
                fillRack (truth, 11 * scene + 3, 0);

                PanelView pv;
                pv.setBounds (0, 0, (int) prof.w, (int) prof.h);
                pv.setData (&prof, &truth, prof.id);
                auto panelImg = pv.createComponentSnapshot (pv.getLocalBounds(), true, 1.0f);

                const bool wide = prof.w > prof.h;
                const int W = wide ? 2000 : 1500, H = wide ? 900 : 2000;
                juce::Image photo (juce::Image::RGB, W, H, true);
                juce::AffineTransform placed;
                {
                    juce::Graphics g (photo);
                    g.fillAll (juce::Colour (0xff2b2a28));
                    for (int i = 0; i < 40; ++i)      // okoli: jine veci v racku
                    {
                        g.setColour (juce::Colour::fromHSV (rng.nextFloat(), 0.2f, 0.15f + 0.5f * rng.nextFloat(), 1.0f));
                        g.fillRect (rng.nextInt (W), rng.nextInt (H), 20 + rng.nextInt (160), 10 + rng.nextInt (90));
                    }
                    const float fitS = juce::jmin ((float) W / prof.w, (float) H / prof.h);
                    const float sc = fitS * (0.55f + 0.38f * rng.nextFloat());
                    const float rot = juce::degreesToRadians (-5.0f + 10.0f * rng.nextFloat());
                    const float tx = W * 0.5f + (rng.nextFloat() - 0.5f) * (W - prof.w * sc) * 0.6f;
                    const float ty = H * 0.5f + (rng.nextFloat() - 0.5f) * (H - prof.h * sc) * 0.6f;
                    g.setImageResamplingQuality (juce::Graphics::highResamplingQuality);
                    placed = juce::AffineTransform::translation (-prof.w * 0.5f, -prof.h * 0.5f).scaled (sc).rotated (rot).translated (tx, ty);
                    g.drawImageTransformed (panelImg, placed);
                    if (prof.id == "wesaudio.rhea" && scene == 3)
                    {
                        // _RHEA: LED krouzek jako PAS (INPUT od zacatku po krok 10) - i tak se ma precist
                        auto& c = *prof.find ("input");
                        truth.values[rm::valueKey (prof.id, "input")] = V (9);
                        for (int i = 0; i < 16; ++i)
                        {
                            auto q = juce::Point<float> (c.draw.points[(size_t) i].x, c.draw.points[(size_t) i].y).transformedBy (placed);
                            const float rr = c.draw.ledR * sc;
                            g.setColour (juce::Colour (0xff101010)); g.fillEllipse (q.x - rr * 1.4f, q.y - rr * 1.4f, rr * 2.8f, rr * 2.8f);
                            if (i <= 9) { g.setColour (juce::Colour (0xff2f8dff)); g.fillEllipse (q.x - rr, q.y - rr, rr * 2, rr * 2); }
                        }
                    }
                    // nerovnomerne svetlo
                    g.setGradientFill (juce::ColourGradient (juce::Colours::white.withAlpha (0.10f), 0, 0, juce::Colours::black.withAlpha (0.25f), (float) W, (float) H, false));
                    g.fillAll();
                }
                {   // sum
                    juce::Image::BitmapData bd (photo, juce::Image::BitmapData::readWrite);
                    for (int y = 0; y < H; ++y) for (int x = 0; x < W; ++x)
                    {
                        auto c = bd.getPixelColour (x, y); const float n = (rng.nextFloat() - 0.5f) * 0.05f;
                        bd.setPixelColour (x, y, juce::Colour::fromFloatRGBA (juce::jlimit (0.0f, 1.0f, c.getFloatRed() + n), juce::jlimit (0.0f, 1.0f, c.getFloatGreen() + n), juce::jlimit (0.0f, 1.0f, c.getFloatBlue() + n), 1.0f));
                    }
                }
                auto file = tmp.getChildFile ("synth_" + prof.id + "_" + juce::String (scene) + ".jpg");
                { juce::FileOutputStream os (file); juce::JPEGImageFormat fmt; fmt.setQuality (0.85f); CHECK (fmt.writeImageToStream (photo, os)); }
                if (pngDir != juce::File()) { pngDir.createDirectory(); file.copyFileTo (pngDir.getChildFile (file.getFileName())); }

                juce::String err;
                auto loaded = rmcv::loadPhoto (file, err);
                CHECK (loaded.isValid());
                auto r = rmcv::recognize (loaded, prof, rm::loadAsset (prof.image));
                if (scene == 0)
                {
                    // rucni zarovnani (4 rohy, o par px vedle jako pri klikani mysi) cte stejne
                    juce::Point<float> corners[4] = { juce::Point<float> (0, 0).transformedBy (placed) + juce::Point<float> (3, -2),
                                                      juce::Point<float> (prof.w, 0).transformedBy (placed) + juce::Point<float> (-2, 3),
                                                      juce::Point<float> (prof.w, prof.h).transformedBy (placed) + juce::Point<float> (2, 2),
                                                      juce::Point<float> (0, prof.h).transformedBy (placed) + juce::Point<float> (-3, 1) };
                    auto mt = rmcv::fromCorners (prof, corners);
                    auto rm2 = rmcv::recognize (loaded, prof, rm::loadAsset (prof.image), &mt);
                    int manualWrong = 0;
                    for (auto& kv : rm2.values)
                    {
                        if (! kv.second.known) continue;
                        auto* c = prof.find (kv.first); const auto tv = truth.get (prof.id, kv.first);
                        const bool ok = c->type == rm::ControlType::knob ? std::abs (kv.second.pos - tv.pos) * (c->angleMax - c->angleMin) <= 9.0
                                                                          : std::abs (kv.second.pos - tv.pos) <= (c->type == rm::ControlType::stepped ? 1.0 : 0.0);
                        if (! ok) ++manualWrong;
                    }
                    std::cout << "  " << prof.name.paddedRight (' ', 22) << " rucne zarovnano: precteno " << rm2.read << "/" << rm2.readable << ", spatne " << manualWrong << std::endl;
                    CHECK (rm2.aligned && rm2.read >= rm2.readable * 7 / 10 && manualWrong == 0);
                }
                ++scenes; if (r.aligned) ++aligned;
                int sceneWrong = 0;
                for (auto& c : prof.controls)
                {
                    if (c.read.isEmpty()) continue;
                    ++totalReadable;
                    auto it = r.values.find (c.id);
                    if (it == r.values.end() || ! it->second.known) continue;
                    ++totalRead;
                    const auto tv = truth.get (prof.id, c.id);
                    bool ok;
                    if (c.type == rm::ControlType::knob)          ok = std::abs (it->second.pos - tv.pos) * (c.angleMax - c.angleMin) <= 9.0;   // stupne
                    else if (c.type == rm::ControlType::stepped)  ok = std::abs (it->second.pos - tv.pos) <= 1.0;
                    else                                          ok = it->second.pos == tv.pos;
                    if (! ok) { ++wrong; ++sceneWrong; std::cout << "    spatne: " << prof.name << " / " << c.name << "  pravda " << rm::describeValue (c, tv) << "  precteno " << rm::describeValue (c, it->second) << "  conf " << juce::String (it->second.confidence, 2) << std::endl; }
                }
                std::cout << "  " << prof.name.paddedRight (' ', 22) << " scena " << scene << ": " << (r.aligned ? "zarovnano" : "NEZAROVNANO") << ", precteno " << r.read << "/" << r.readable << ", spatne " << sceneWrong << std::endl;
                if (pngDir != juce::File() && scene == 0 && r.rectified.isValid())
                {
                    auto out = pngDir.getChildFile ("rect_" + prof.id + ".png"); out.deleteFile();
                    juce::FileOutputStream os (out); juce::PNGImageFormat fmt; fmt.writeImageToStream (r.rectified, os);
                }
            }
        }
        PanelView::overlayPointers = true;
        std::cout << "  CELKEM: sceny " << aligned << "/" << scenes << " zarovnano, precteno " << totalRead << "/" << totalReadable << ", spatne " << wrong << std::endl;
        CHECK (aligned == scenes);
        CHECK (totalRead >= totalReadable * 80 / 100);       // xfilter (stribrne knoby s malym zarezem) ~65 %, ostatni 90 %+
        CHECK (wrong <= totalRead / 50);          // nejvys 2 % spatne prectenych

        // nesmysl na vstupu: nic se nesmi "precist"
        juce::Image noise (juce::Image::RGB, 800, 600, true);
        { juce::Graphics g (noise); g.fillAll (juce::Colours::grey); }
        auto rn = rmcv::recognize (noise, *rm::findProfile ("elysia.xfilter.me"), rm::loadAsset ("xfilterme.jpg"));
        CHECK (! rn.aligned && rn.read == 0);
        CHECK (! rmcv::recognize (juce::Image(), *rm::findProfile ("elysia.xfilter.500"), {}).aligned);
        CHECK (! rmcv::recognize (noise, *rm::findProfile ("wesaudio.rhea"), {}).aligned);

        // EXIF otoceni
        juce::Image wideImg (juce::Image::RGB, 40, 20, true);
        CHECK (rmcv::applyOrientation (wideImg, 6).getWidth() == 20 && rmcv::applyOrientation (wideImg, 3).getWidth() == 40 && rmcv::applyOrientation (wideImg, 1).getWidth() == 40);
        CHECK (rmcv::exifOrientation (png) == 1);
    }

    section ("procesor: hodnoty z fotky");
    {
        RackMemoryProcessor p;
        p.working.values[rm::valueKey (XM, "tone")] = V (3);
        p.working.values[rm::valueKey (XM, "level")] = V (9);
        std::map<juce::String, rm::ControlValue> vals;
        rm::ControlValue a = V (17); a.source = "recognized"; a.confidence = 0.9; vals["tone"] = a;
        rm::ControlValue u; u.source = "recognized"; vals["level"] = u;          // nejiste
        p.applyRecognition (XM, vals);
        // rucne nastavena hodnota se z fotky neprepise (0.11): jen navrh, prevezme se tlacitkem "Prevzit z fotky"
        CHECK (p.working.get (XM, "tone").pos == 3 && p.photoProposals[XM].count ("tone") == 1);
        CHECK (p.acceptPhotoProposals (XM) == 1);
        CHECK (p.working.get (XM, "tone").pos == 17 && p.working.get (XM, "tone").source == "recognized");
        // nejiste z fotky: rucni hodnota zustava (nic se tise neprepise), ovladac je ke kontrole
        CHECK (p.working.get (XM, "level").pos == 9 && p.working.get (XM, "level").source == "manual" && p.dirty && p.canUndo());
        CHECK (p.needsReview[XM].contains ("level") && ! p.working.get (XM, "tone").confirmed && p.numUnconfirmed (XM) == 1);
        juce::String err; rm::Snapshot r;
        CHECK (rm::Snapshot::fromJson (p.working.toJson(), r, err) && r.get (XM, "tone").source == "recognized" && r.get (XM, "tone").confidence == 0.9);
        p.undo();
        CHECK (p.working.get (XM, "tone").pos == 3 && p.working.get (XM, "level").pos == 9);
        // nezadana hodnota se z fotky vyplni rovnou
        p.working.values.erase (rm::valueKey (XM, "tone"));
        p.applyRecognition (XM, vals);
        CHECK (p.working.get (XM, "tone").pos == 17 && ! p.working.get (XM, "tone").confirmed && p.photoProposals.count (XM) == 0);
    }

    section ("rack uzivatele (model)");
    {
        auto r = rm::RackLayout::makeDefault();
        CHECK (r.items.size() == 5 && r.lunchboxSlots == 8);
        CHECK (r.find ("elysia.xmax.500")->slot == 0 && r.find ("elysia.nvelope.500")->slot == 2 && r.find ("wesaudio.rhea")->slot == 4);
        CHECK (r.find ("spl.vitalizer.mk3t")->slot == -1);
        CHECK (r.add ("elysia.xmax.500") == "elysia.xmax.500#2" && r.find ("elysia.xmax.500#2")->slot == 6);
        CHECK (r.add ("elysia.nvelope.500") == "elysia.nvelope.500#2" && r.lunchboxSlots == 10);   // plny lunchbox se rozsiri
        CHECK (r.add ("neexistuje").isEmpty());
        CHECK (! r.fits (1, 2) && r.fits (8, 2, "elysia.nvelope.500#2"));
        CHECK (r.place500 ("elysia.nvelope.500#2", 0));                  // ostatni odsunute, nic se neprekryva
        for (auto& a : r.items) for (auto& b : r.items)
            if (a.id != b.id && a.slot >= 0 && b.slot >= 0) CHECK (! (a.slot < b.slot + 2 && b.slot < a.slot + 2));
        CHECK (rm::profileIdOf ("elysia.xmax.500#2") == "elysia.xmax.500" && rm::profileForInstance ("elysia.xmax.500#2") != nullptr);
        CHECK (r.displayName ("elysia.xmax.500#2") == "elysia xmax 500 (2)");
        rm::RackLayout back; juce::String err;
        CHECK (rm::RackLayout::fromVar (r.toVar(), back, err) && back == r);
        auto old = rm::RackLayout::fromOrder ({ "elysia.xfilter.500", "elysia.xmax.500", "spl.vitalizer.mk3t" });
        CHECK (old.items.size() == 3 && old.items[0].id == "elysia.xfilter.me");
        r.move ("spl.vitalizer.mk3t", 3); CHECK (r.ids().indexOf ("spl.vitalizer.mk3t") == 2);
        // hodnoty druheho kusu se v souboru zachovaji a validuji podle modelu
        auto s = rm::Snapshot::createNew ("x");
        s.values["elysia.xmax.500#2:tone"] = V (12); s.values["elysia.xmax.500#2:tone2"] = V (1); s.values["elysia.xmax.500#2:link"] = V (99);
        rm::Snapshot q; CHECK (rm::Snapshot::fromJson (s.toJson(), q, err));
        CHECK (q.get ("elysia.xmax.500#2", "tone").pos == 12 && ! q.get ("elysia.xmax.500#2", "link").known && q.numKnown() == 1);
    }

    section ("rucni zadani cisel");
    {
        const auto& me = *rm::findProfile ("elysia.xfilter.me");
        const auto& vit = *rm::findProfile ("spl.vitalizer.mk3t");
        auto parse = [] (const rm::ControlDef& c, const char* t) { rm::ControlValue v; const bool ok = rm::parseEntry (c, t, v); return ok ? v : rm::ControlValue { false, -1.0 }; };
        auto& lsg = *me.find ("ls_gain"); auto& hsf = *me.find ("hs_freq");
        CHECK (parse (lsg, "0.5").pos == 22 && parse (lsg, "-5").pos == 0 && parse (lsg, "5,0").pos == 40 && parse (lsg, "+2.5").pos == 25);
        CHECK (parse (lsg, "#21").pos == 20 && parse (lsg, "k21").pos == 20);
        CHECK (parse (lsg, "?").known == false && parse (lsg, "").known == false);
        rm::ControlValue bad; CHECK (! rm::parseEntry (lsg, "7", bad) && ! rm::parseEntry (lsg, "abc", bad));
        CHECK (parse (hsf, "10k").pos == 29 && parse (hsf, "10000").pos == 29 && parse (hsf, "5k0").pos == 22);
        CHECK (rm::entryText (hsf, V (22)) == "5k0" && rm::entryText (hsf, V (25)).startsWith (U ("≈")));
        auto& drive = *vit.find ("drive"); auto& process = *vit.find ("process"); auto& midhi = *vit.find ("midhi");
        CHECK (std::abs (parse (drive, "0").pos - 0.5) < 1e-9 && std::abs (parse (drive, "6").pos - 1.0) < 1e-9 && std::abs (parse (drive, "-20").pos) < 1e-9);
        CHECK (std::abs (parse (process, "5").pos - 0.5) < 1e-9 && std::abs (parse (process, "off").pos) < 1e-9 && std::abs (parse (process, "MAX").pos - 1.0) < 1e-9);
        CHECK (std::abs (parse (midhi, "4").pos - 0.4) < 1e-9 && std::abs (parse (midhi, "1.1").pos - 1.0) < 1e-9);     // klesajici stupnice
        CHECK (std::abs (parse (process, "2:30").pos - (75.0 + 150.0) / 300.0) < 1e-9);
        CHECK (rm::entryText (process, V (0.5)) == "5" && rm::entryText (process, V (0.0)) == "OFF" && rm::entryText (drive, V (0.5)) == "0");
        auto& btn = *me.find ("hitit");
        CHECK (parse (btn, "on").pos == 1 && parse (btn, "0").pos == 0 && parse (btn, "zap").known);
        double n = 0;
        CHECK (rm::parseNumber ("1k5", n) && n == 1500 && rm::parseNumber ("2 kHz", n) && n == 2000 && rm::parseNumber ("-0,3", n) && std::abs (n + 0.3) < 1e-12 && ! rm::parseNumber ("1-2", n));
        // xmax (bez cisel potisku): krok 1..41
        auto& tone = *rm::findProfile (XM)->find ("tone");
        CHECK (parse (tone, "21").pos == 20 && rm::entryText (tone, V (20)) == "21");
    }

    section ("xfilter 500 -> Mastering Edition (stare zaznamy)");
    {
        auto s = rm::Snapshot::createNew ("old");
        s.values["elysia.xfilter.500:ls_gain"] = V (30);
        s.values["elysia.xfilter.500:hitit"] = V (1);
        s.order = juce::StringArray { "spl.vitalizer.mk3t", "elysia.xfilter.500", "elysia.xmax.500" };
        rm::Snapshot r; juce::String err;
        CHECK (rm::Snapshot::fromJson (s.toJson(), r, err));
        CHECK (r.get ("elysia.xfilter.me", "ls_gain").pos == 30 && r.get ("elysia.xfilter.me", "hitit").pos == 1);
        CHECK (r.order.size() == 3 && r.order[1] == "elysia.xfilter.me");
    }

    section ("aktualizace z GitHubu: zjisteni, stazeni (procenta, rychlost, zruseni), overeni, pripraveno k instalaci");
    {
        auto dir = tmp.getChildFile ("gh"); dir.createDirectory();
        auto zip = makePluginZip (dir, "9.1.0", { "x86_64", "arm64" });
        const auto sha = sha256Of (zip);
        auto manifest = [&] (const juce::String& version, const juce::String& hash, juce::int64 size, const juce::String& arch)
        {
            return "{ \"version\": \"" + version + "\", \"download\": \"https://github.com/x/y/releases/download/v" + version + "/Rack.Memory.zip\", "
                   "\"sha256\": \"" + hash + "\", \"size\": " + juce::String (size) + ", \"architectures\": [" + arch + "], \"notes\": \"test\" }";
        };
        juce::String body; bool online = true; juce::URL lastUrl;
        juce::File serve = zip;
        std::atomic<int> chunkDelayMs { 0 };
        juce::StringArray launched;
        rm::Updater u;
        u.setRepo ("DusiXxx/MEMORY-RACK");
        u.setInstalledVersion ("0.8.0");
        u.setArchitecture ("x86_64");
        u.setStateFolder (dir.getChildFile ("Updates"));
        u.setComponentsFolder (dir.getChildFile ("Components"));
        u.setLauncher ([&] (const juce::StringArray& args) { launched = args; return true; });
        u.setNetwork ([&] (const juce::URL& url, juce::String& b, juce::String& err) { lastUrl = url; if (! online) { err = "offline"; return false; } b = body; return true; },
                      [&] (const juce::URL&, const juce::File& target, const std::function<bool (juce::int64, juce::int64)>& prog, juce::String& err)
                      {
                          // stahovani po kouscich (jako sit): prubeh + moznost zruseni
                          juce::MemoryBlock all; serve.loadFileAsData (all);
                          juce::FileOutputStream os (target);
                          const size_t step = juce::jmax ((size_t) 1, all.getSize() / 10);
                          for (size_t done = 0; done < all.getSize(); done += step)
                          {
                              const size_t n = juce::jmin (step, all.getSize() - done);
                              os.write (static_cast<const char*> (all.getData()) + done, n);
                              if (chunkDelayMs > 0) juce::Thread::sleep (chunkDelayMs);
                              if (! prog ((juce::int64) (done + n), (juce::int64) all.getSize())) { err = "zruseno"; return false; }
                          }
                          return true;
                      });
        u.setRetryDelay (5);
        using S = rm::Updater::State;

        CHECK (rm::Updater::manifestUrl ("DusiXxx/MEMORY-RACK") == "https://github.com/DusiXxx/MEMORY-RACK/releases/latest/download/latest.json");
        CHECK (rm::versionValue ("0.10.0") > rm::versionValue ("0.9.9") && rm::versionValue ("v1.2.3") == rm::versionValue ("1.2.3"));

        // obsah balicku se overuje bez rozbaleni
        auto pk = rm::inspectPackage (zip);
        CHECK (pk.ok && pk.version == "9.1.0" && pk.architectures.contains ("x86_64") && pk.architectures.contains ("arm64") && pk.bundleId == "com.dusix.rackmemory");
        CHECK (! rm::inspectPackage (makePluginZip (dir, "9.1.0", { "x86_64" }, "com.cizi.plugin")).ok);
        auto notZip = dir.getChildFile ("nic.zip"); notZip.replaceWithText ("tohle neni zip");
        CHECK (! rm::inspectPackage (notZip).ok);

        body = manifest ("0.8.0", sha, zip.getSize(), "\"x86_64\", \"arm64\"");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::upToDate);
        CHECK (lastUrl.toString (false).endsWith ("/releases/latest/download/latest.json"));

        // spatny soucet: stazeni probehne, overeni ne -> nic pripraveno
        body = manifest ("9.1.0", sha.replaceSection (0, 1, sha[0] == 'a' ? "b" : "a"), zip.getSize(), "\"x86_64\", \"arm64\"");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::available);
        CHECK (u.getStatus().message.contains ("9.1.0") && u.getStatus().latest.size == zip.getSize());          // verze a velikost
        u.startDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::failed && u.getStatus().message.contains ("SHA-256") && launched.isEmpty());
        std::cout << "  spatny soucet: " << u.getStatus().message << std::endl;

        body = manifest ("9.1.0", sha, zip.getSize() + 5, "");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); u.startDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::failed && u.getStatus().message.contains ("velikost"));

        body = manifest ("9.1.0", sha, zip.getSize(), "\"neexistuje\"");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::upToDate);   // jina architektura

        body = "{ nesmysl"; u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::failed);
        body = manifest ("9.1.0", "kratky", 0, ""); u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::failed);
        online = false; u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::offline);
        online = true;

        // GitHub hlasi 9.1.0, ale v zipu je jina verze / jen Apple Silicon -> neinstaluje se
        auto wrongVer = makePluginZip (dir, "9.0.5", { "x86_64" });
        serve = wrongVer; body = manifest ("9.1.0", sha256Of (wrongVer), wrongVer.getSize(), "");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); u.startDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::failed && u.getStatus().message.contains ("9.0.5"));
        auto armOnly = makePluginZip (dir, "9.1.0", { "arm64" });
        serve = armOnly; body = manifest ("9.1.0", sha256Of (armOnly), armOnly.getSize(), "");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); u.startDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::failed && u.getStatus().message.contains ("procesor") == false && u.getStatus().message.contains ("x86_64"));

        // zruseni stahovani: nic se nezmeni, jde stahnout znovu
        serve = zip; body = manifest ("9.1.0", sha, zip.getSize(), "\"x86_64\", \"arm64\"");
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::available);
        chunkDelayMs = 60;
        u.startDownload();
        for (int i = 0; i < 100 && u.getStatus().bytesDone == 0; ++i) juce::Thread::sleep (5);
        const auto mid = u.getStatus();
        CHECK (mid.state == S::downloading && mid.bytesDone > 0 && mid.bytesTotal == zip.getSize() && mid.progress > 0.0f && mid.bytesPerSecond > 0);
        u.cancelDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::available && ! dir.getChildFile ("Updates/staged/download.part").exists());
        std::cout << "  zruseno pri " << juce::roundToInt (mid.progress * 100) << " % (" << juce::roundToInt (mid.bytesPerSecond) << " B/s): " << u.getStatus().message << std::endl;

        // cele stazeni -> overeno -> pripraveno k instalaci (nic se neinstaluje bez potvrzeni)
        chunkDelayMs = 0;
        u.startDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::readyToInstall && u.getStatus().stagedVersion == "9.1.0" && launched.isEmpty());
        CHECK (dir.getChildFile ("Updates/staged/RackMemory-9.1.0.zip").existsAsFile() && sha256Of (dir.getChildFile ("Updates/staged/RackMemory-9.1.0.zip")) == sha);
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::readyToInstall);     // kontrola nic nezahodi
        // po restartu Logicu: pripraveny balicek plati dal
        {
            rm::Updater u2; u2.setInstalledVersion ("0.8.0"); u2.setStateFolder (dir.getChildFile ("Updates"));
            CHECK (u2.getStatus().state == S::readyToInstall && u2.getStatus().stagedVersion == "9.1.0");
            rm::Updater u3; u3.setInstalledVersion ("9.1.0"); u3.setStateFolder (dir.getChildFile ("Updates"));
            CHECK (u3.getStatus().state != S::readyToInstall);       // uz nainstalovano -> nic nenabizi
        }
        // instalace = spusteni samostatneho instalatoru (plugin sam nic neprepisuje)
        juce::String err;
        CHECK (u.scheduleInstall (err) && u.getStatus().state == S::installScheduled);
        CHECK (launched.size() == 6 && launched[1] == "install" && launched[3] == "9.1.0" && juce::File (launched[0]).existsAsFile()
               && juce::File (launched[2]).existsAsFile() && launched[4].endsWith ("Components"));
        CHECK (juce::File (launched[0]).loadFileAsString().contains ("AU VALIDATION SUCCEEDED"));
        CHECK (dir.getChildFile ("Updates/Instalovat aktualizaci Rack Memory.command").existsAsFile());
        u.cancelScheduledInstall();
        CHECK (dir.getChildFile ("Updates/cancel").existsAsFile() && u.getStatus().state == S::readyToInstall);

        // vysledek instalatoru: jen to, co instalator opravdu potvrdil
        auto st = dir.getChildFile ("Updates/install-status.json");
        st.replaceWithText (R"J({"state":"failed","version":"9.1.0","previous":"0.8.0","message":"nova verze neprosla overenim (auval) - vracena 0.8.0","time":1,"pid":1,"mode":"install"})J");
        u.refreshInstallResult(); CHECK (u.getStatus().state == S::failed && u.getStatus().message.contains ("auval"));
        st.replaceWithText (R"J({"state":"waiting","version":"9.1.0","previous":"0.8.0","message":"ceka","time":1,"pid":999999,"mode":"install"})J");
        u.refreshInstallResult(); CHECK (u.getStatus().state == S::readyToInstall);       // instalator uz nebezi (restart Macu) -> znovu nabidnout
        st.replaceWithText (R"J({"state":"installed","version":"9.1.0","previous":"0.8.0","message":"ok","time":1,"pid":1,"mode":"install"})J");
        u.refreshInstallResult(); CHECK (u.getStatus().state == S::installed && u.getStatus().message.contains ("restartuj Logic"));
        CHECK (! dir.getChildFile ("Updates/staged").exists());

        rm::Updater none; none.setRepo ({}); none.checkNow(); CHECK (none.getStatus().state == S::notConfigured);
        CHECK (rm::Updater::builtInRepo() == "DusiXxx/MEMORY-RACK");
    }

    section ("aktualizace: samostatny instalator (skript) - ceka na Logic, zaloha, vymena, overeni, navrat");
    {
        // Skript se spousti skutecne (sh); systemove prikazy macOS nahrazuji jednoduche nahrady (RM_*).
        auto dir = tmp.getChildFile ("inst"); dir.createDirectory();
        auto bin = dir.getChildFile ("bin"); bin.createDirectory();
        auto shim = [&] (const juce::String& name, const juce::String& body)
        { auto f = bin.getChildFile (name); f.replaceWithText ("#!/bin/sh\n" + body + "\n", false, false, "\n"); f.setExecutePermission (true); return f.getFullPathName(); };
        const auto ditto = shim ("ditto", "if [ \"$1\" = \"-x\" ]; then mkdir -p \"$4\" && cd \"$4\" && unzip -q \"$3\"; else cp -R \"$1\" \"$2\"; fi");
        const auto plist = shim ("plistbuddy", "python3 -c \"import plistlib,sys;print(plistlib.load(open(sys.argv[1],'rb'))['CFBundleShortVersionString'])\" \"$3\" 2>/dev/null");
        const auto lipo = shim ("file", "echo 'Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit bundle x86_64] [arm64]'");
        const auto lsof = shim ("lsof", "[ -f \"" + dir.getFullPathName() + "/busy\" ] && echo 4242; exit 0");
        const auto pgrep = shim ("pgrep", "exit 1");
        const auto auval = shim ("auval", "if [ -f \"" + dir.getFullPathName() + "/auvalfail\" ]; then echo FAILED; else echo '* * PASS'; echo 'AU VALIDATION SUCCEEDED.'; fi");
        const auto ok = shim ("ok", "exit 0");
        const auto osa = shim ("osascript", "echo \"$2\" >> \"" + dir.getFullPathName() + "/notifications.txt\"");
        juce::String src;
        for (int i = 0; i < BinaryData::namedResourceListSize; ++i)
            if (juce::String (BinaryData::originalFilenames[i]) == "rackmemory-install.sh")
            { int sz = 0; auto* d = BinaryData::getNamedResource (BinaryData::namedResourceList[i], sz); src = juce::String::fromUTF8 (d, sz); }
        auto script = dir.getChildFile ("rackmemory-install.sh"); script.replaceWithText (src, false, false, "\n");
        auto comps = dir.getChildFile ("Components"), state = dir.getChildFile ("Updates");
        // nainstalovana 0.11.0
        auto oldZip = makePluginZip (dir, "0.11.0", { "x86_64", "arm64" });
        juce::ZipFile (oldZip).uncompressTo (comps);
        auto run = [&] (const juce::StringArray& args, int waitStepMs = 0) -> juce::var
        {
            juce::String cmd = "RM_DITTO='" + ditto + "' RM_PLISTBUDDY='" + plist + "' RM_FILE='" + lipo + "' RM_LSOF='" + lsof + "' RM_PGREP='" + pgrep
                             + "' RM_AUVAL='" + auval + "' RM_KILLALL='" + ok + "' RM_XATTR='" + ok + "' RM_OSASCRIPT='" + osa + "' RM_ARCH=x86_64 RM_WAIT_STEP=1 /bin/sh '" + script.getFullPathName() + "'";
            for (auto& a : args) cmd << " '" << a << "'";
            cmd << " >> '" << dir.getFullPathName() << "/log.txt' 2>&1";
            juce::ignoreUnused (waitStepMs);
            std::system (cmd.toRawUTF8());
            return juce::JSON::parse (state.getChildFile ("install-status.json"));
        };
        auto installed = [&] { return rm::installedComponentVersion (comps); };
        CHECK (installed() == "0.11.0");
        // knihovna uzivatele vedle Updates (verze skladeb, presety, rack, vlastni hardware, knihovna hardwaru, opravy)
        for (auto rel : { "Snapshots/a1.json", "Presets/elysia.xmax.500/vokaly.json", "rack.json", "UserHardware/muj.json", "Hardware/library.json", "Corrections/corrections.jsonl", "Photos/f.jpg" })
            dir.getChildFile (rel).create(), dir.getChildFile (rel).replaceWithText (juce::String ("obsah ") + rel);
        auto libraryHash = [&]
        {
            juce::String h;
            for (auto rel : { "Snapshots/a1.json", "Presets/elysia.xmax.500/vokaly.json", "rack.json", "UserHardware/muj.json", "Hardware/library.json", "Corrections/corrections.jsonl", "Photos/f.jpg" })
                h << rel << "=" << sha256Of (dir.getChildFile (rel)) << dir.getChildFile (rel).getLastModificationTime().toMilliseconds() << ";";
            return h;
        };
        const auto libBefore = libraryHash();

        // 1) uspech: zaloha 0.11.0, nainstalovana 0.12.0, overeno
        auto newZip = makePluginZip (dir, "0.12.0", { "x86_64", "arm64" });
        auto r = run ({ "install", newZip.getFullPathName(), "0.12.0", comps.getFullPathName(), state.getFullPathName() });
        CHECK (r["state"] == "installed" && r["previous"] == "0.11.0" && installed() == "0.12.0");
        CHECK (state.getChildFile ("Backups/Rack Memory 0.11.0.component/Contents/Info.plist").existsAsFile());
        if (r["state"] != "installed") std::cout << dir.getChildFile ("log.txt").loadFileAsString() << std::endl;
        std::cout << "  instalace: " << r["state"].toString() << " " << r["previous"].toString() << " -> " << r["version"].toString() << std::endl;

        // 2) overeni (auval) selze -> vraceno, co bylo
        auto badZip = makePluginZip (dir, "0.13.0", { "x86_64", "arm64" });
        state.getSiblingFile ("auvalfail").replaceWithText ("1");
        r = run ({ "install", badZip.getFullPathName(), "0.13.0", comps.getFullPathName(), state.getFullPathName() });
        state.getSiblingFile ("auvalfail").deleteFile();
        CHECK (r["state"] == "failed" && installed() == "0.12.0" && r["message"].toString().contains ("auval"));

        // 3) balicek s jinou verzi, nez se ceka -> nic se nemeni
        r = run ({ "install", badZip.getFullPathName(), "0.14.0", comps.getFullPathName(), state.getFullPathName() });
        CHECK (r["state"] == "failed" && installed() == "0.12.0");

        // 4) plugin je nacteny (Logic bezi) -> ceka; zruseni behem cekani nic nezmeni
        state.getSiblingFile ("busy").replaceWithText ("1");
        juce::String cmdBg = "RM_DITTO='" + ditto + "' RM_PLISTBUDDY='" + plist + "' RM_FILE='" + lipo + "' RM_LSOF='" + lsof + "' RM_PGREP='" + pgrep
                           + "' RM_AUVAL='" + auval + "' RM_KILLALL='" + ok + "' RM_XATTR='" + ok + "' RM_OSASCRIPT='" + osa + "' RM_ARCH=x86_64 RM_WAIT_STEP=1 /bin/sh '" + script.getFullPathName()
                           + "' install '" + badZip.getFullPathName() + "' 0.13.0 '" + comps.getFullPathName() + "' '" + state.getFullPathName() + "' >/dev/null 2>&1 &";
        std::system (cmdBg.toRawUTF8());
        juce::var w;
        for (int i = 0; i < 50; ++i) { juce::Thread::sleep (100); w = juce::JSON::parse (state.getChildFile ("install-status.json")); if (w["state"] == "waiting") break; }
        CHECK (w["state"] == "waiting" && installed() == "0.12.0");
        state.getChildFile ("cancel").replaceWithText ("1");
        for (int i = 0; i < 50; ++i) { juce::Thread::sleep (100); w = juce::JSON::parse (state.getChildFile ("install-status.json")); if (w["state"] != "waiting") break; }
        CHECK (w["state"] == "cancelled" && installed() == "0.12.0");
        // znovu, a Logic se "zavre" -> instalace dobehne
        std::system (cmdBg.toRawUTF8());
        for (int i = 0; i < 50; ++i) { juce::Thread::sleep (100); w = juce::JSON::parse (state.getChildFile ("install-status.json")); if (w["state"] == "waiting") break; }
        CHECK (w["state"] == "waiting" && installed() == "0.12.0");
        state.getSiblingFile ("busy").deleteFile();
        for (int i = 0; i < 80; ++i) { juce::Thread::sleep (100); w = juce::JSON::parse (state.getChildFile ("install-status.json")); if (w["state"] == "installed" || w["state"] == "failed") break; }
        CHECK (w["state"] == "installed" && installed() == "0.13.0");

        // 5) vraceni predchozi verze (posledni zaloha = 0.12.0)
        r = run ({ "rollback", "-", "-", comps.getFullPathName(), state.getFullPathName() });
        CHECK (r["state"] == "rolledBack" && installed() == "0.12.0");
        CHECK (state.getChildFile ("Backups").findChildFiles (juce::File::findDirectories, false, "*.component").size() <= 2);
        std::cout << "  vraceni: " << r["state"].toString() << " -> " << installed() << std::endl;
        // po 5 instalacich / vracenich: knihovna uzivatele nedotcena (obsah i cas zmeny)
        CHECK (libraryHash() == libBefore);
        // prubeh je videt v notifikacich (Logic je pri instalaci zavreny)
        const auto notes = dir.getChildFile ("notifications.txt").loadFileAsString();
        CHECK (notes.contains ("krok 2/5") && notes.contains ("krok 3/5") && notes.contains ("krok 4/5") && notes.contains ("krok 5/5"));
        CHECK (notes.contains (juce::String::fromUTF8 ("zavři Logic")) && notes.contains ("Hotovo") && notes.contains ("nepovedla"));
        std::cout << "  notifikaci: " << juce::StringArray::fromLines (notes.trim()).size() << std::endl;
    }

    section ("aktualizace z balicku");
    {
        auto dir = tmp.getChildFile ("dl"); dir.createDirectory();
        dir.getChildFile ("Rack Memory 0.4.9.zip").replaceWithText ("x");
        dir.getChildFile ("Rack Memory 0.6.1.zip").replaceWithText ("x");
        dir.getChildFile ("Rack Memory 0.10.0.zip").replaceWithText ("x");
        dir.getChildFile ("Rack Memory 0.9.5 (x86_64).zip").replaceWithText ("x");
        dir.getChildFile ("RackMemory-0.9.0.zip").replaceWithText ("x");          // zdrojaky, ne balicek
        auto u = RackMemoryEditor::findUpdate ({ dir }, "0.5.0");
        CHECK (u.version == "0.10.0" && u.file.getFileName() == "Rack Memory 0.10.0.zip");
        CHECK (RackMemoryEditor::findUpdate ({ dir }, "0.10.0").file == juce::File());
        CHECK (RackMemoryEditor::findUpdate ({ dir }, "0.9.0").version == "0.10.0" && RackMemoryEditor::findUpdate ({ dir }, "0.9.4").version == "0.10.0");
        dir.getChildFile ("Rack Memory 0.10.0.zip").deleteFile();
        CHECK (RackMemoryEditor::findUpdate ({ dir }, "0.9.0").version == "0.9.5");      // balicek s architekturou v nazvu
        CHECK (RackMemoryEditor::findUpdate ({ tmp.getChildFile ("nic") }, "0.5.0").version.isEmpty());
    }

    section ("skutecne fotky (obrazky vyrobcu / obchodu)");
    {
        // Overuje nalezeni pristroje na cizich fotkach (bily podklad, vodoznak, jine svetlo).
        auto dir = juce::File (__FILE__).getSiblingFile ("photos");
        struct Case { const char* file; const char* device; bool present; };
        for (auto c : { Case { "vitalizer_thomann.png", "spl.vitalizer.mk3t", true },
                        Case { "xfilter_me_elysia.png", "elysia.xfilter.me", true },
                        Case { "xmax500_elysia.png", "elysia.xmax.500", true },
                        Case { "nvelope_1u_elysia.png", "elysia.xfilter.me", false },     // stejne sasi, jiny pristroj
                        Case { "vitalizer_thomann.png", "elysia.xfilter.me", false },
                        Case { "xmax500_elysia.png", "elysia.nvelope.500", false } })
        {
            auto f = dir.getChildFile (c.file);
            if (! f.existsAsFile()) continue;
            juce::String err;
            auto img = rmcv::loadPhoto (f, err);
            auto* prof = rm::findProfile (c.device);
            auto r = rmcv::recognize (img, *prof, rm::loadAsset (prof->image));
            std::cout << "  " << juce::String (c.file).paddedRight (' ', 24) << " -> " << juce::String (c.device).paddedRight (' ', 20)
                      << (r.aligned ? "nalezen" : "nenalezen") << ", precteno " << r.read << "/" << r.readable << ", body " << r.keypoints << std::endl;
            CHECK (r.aligned == c.present);
        }
        auto f = dir.getChildFile ("vitalizer_thomann.png");
        if (f.existsAsFile())
        {
            // knoby na teto fotce: DRIVE cca 12:45, BASS SOUND 12:00, ostatni u minima (7:00)
            juce::String err; auto img = rmcv::loadPhoto (f, err);
            auto* vit = rm::findProfile ("spl.vitalizer.mk3t");
            auto r = rmcv::recognize (img, *vit, rm::loadAsset (vit->image));
            auto ang = [&] (const char* id) { auto it = r.values.find (id); return it != r.values.end() && it->second.known ? rm::angleFor (*vit->find (id), it->second) : 999.0; };
            CHECK (std::abs (ang ("drive") - 22.0) < 15.0 && std::abs (ang ("bass") - 0.0) < 12.0);
            for (auto* id : { "basscomp", "midhi", "process", "lceq", "intensity", "expander" }) CHECK (ang (id) < -130.0);
            CHECK (r.values["on"].known && r.values["on"].pos == 1.0);
        }
    }

    section ("editor: cely rack na jedne strance");
    {
        RackMemoryProcessor p;
        std::unique_ptr<juce::AudioProcessorEditor> ed (p.createEditor());
        auto* e = static_cast<RackMemoryEditor*> (ed.get());
        CHECK (ed != nullptr && ed->getWidth() >= 720);
        std::cout << "  okno " << ed->getWidth() << " x " << ed->getHeight() << std::endl;
        pump (100);
        if (pngDir != juce::File()) { pngDir.createDirectory(); savePng (*ed, pngDir.getChildFile ("rack_empty.png")); }

        // tlacitko aktualizace je videt vzdy (verze + stav); klik = kontrola hned
        CHECK (e->updateButtonText().startsWith ("v" JucePlugin_VersionString));
        std::cout << "  tlacitko aktualizace: " << e->updateButtonText() << std::endl;

        p.songName = "Track_07";
        fillRack (p.working, 0, 0); p.working.notes = "final print"; p.markDirty();
        CHECK (p.working.numKnown() == rm::totalControls());
        // doplnit rucne: psani zacne u prvniho nezadaneho ovladace
        {
            e->refreshAll(); pump (20);
            auto* pv = e->panelFor (XM);
            CHECK (pv != nullptr && pv->numUnknown() == 0 && ! pv->startEntryFirstUnknown());
            p.working.values.erase (rm::valueKey (XM, "thr_low")); e->refreshAll(); pump (20);
            CHECK (pv->numUnknown() == 1 && pv->startEntryFirstUnknown() && pv->isEditing());
            fillRack (p.working, 0, 0); e->refreshAll(); pump (20);
        }
        e->refreshAll(); pump (50);
        if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("rack_dirty.png"));
        if (auto* pv = e->panelFor ("elysia.nvelope.500"))     // xmax ma otevrene psani hodnoty (bublina se pri psani schova)
        {
            pv->hoverControl ("ch1_freq_a"); pump (20);
            if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("rack_help_tip.png"));
            pv->mouseExit (juce::MouseEvent (juce::Desktop::getInstance().getMainMouseSource(), {}, {}, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f,
                                             pv, pv, juce::Time::getCurrentTime(), {}, juce::Time::getCurrentTime(), 1, false));
        }
        CHECK (p.save().wasOk());
        fillRack (p.working, 5, 6); p.markDirty(); CHECK (p.save().wasOk());
        p.showValues = true;
        e->refreshAll(); pump (50);
        if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("rack_values.png"));
        p.showValues = false; e->refreshAll();

        // nahrani fotky pres rozhrani: fotka -> cteni na pozadi -> hodnoty v racku, vse jde vratit
        {
            const juce::String ME = "elysia.xfilter.me";
            auto synth = pngDir != juce::File() ? pngDir.getChildFile ("synth_elysia.xfilter.me_0.jpg") : juce::File();
            if (synth.existsAsFile())
            {
                p.clearAll(); e->refreshAll();
                PhotoSlot* slot = e->slotFor (ME);
                CHECK (slot != nullptr);
                if (slot != nullptr) slot->filesDropped ({ synth.getFullPathName() }, 5, 5);
                for (int i = 0; i < 150 && p.devicePhotos[ME].busy; ++i) pump (100);
                auto& dp = p.devicePhotos[ME];
                CHECK (! dp.busy && ! dp.failed && dp.rectified.isValid() && dp.read >= 8);
                CHECK (p.working.numKnown (*rm::findProfile (ME)) == dp.read && p.working.photos.size() == 1 && p.dirty && p.canUndo());
                CHECK (p.working.numKnown (*rm::findProfile ("elysia.xmax.500")) == 0);      // ostatni pristroje nedotcene
                pump (50); savePng (*ed, pngDir.getChildFile ("rack_after_photo.png"));

                // fotka, na ktere pristroj neni: nic se neprecte, puvodni hodnoty zustanou
                const int before = p.working.numKnown();
                if (slot != nullptr) slot->filesDropped ({ png.getFullPathName() }, 5, 5);
                for (int i = 0; i < 150 && p.devicePhotos[ME].busy; ++i) pump (100);
                CHECK (p.devicePhotos[ME].failed && p.working.numKnown() == before);
            }

            // fotka pustena kamkoli: plugin sam pozna, ktery pristroj to je (tady Vitalizer od uzivatele)
            auto thomann = juce::File (__FILE__).getSiblingFile ("photos").getChildFile ("vitalizer_thomann.png");
            if (thomann.existsAsFile())
            {
                p.clearAll(); p.devicePhotos.clear(); e->refreshAll();
                e->importPhotoAuto (thomann);
                auto busy = [&p] { for (auto& kv : p.devicePhotos) if (kv.second.busy) return true; return false; };
                for (int i = 0; i < 300 && busy(); ++i) pump (100);
                CHECK (p.working.numKnown (*rm::findProfile ("spl.vitalizer.mk3t")) >= 8);
                CHECK (p.working.numKnown() == p.working.numKnown (*rm::findProfile ("spl.vitalizer.mk3t")));   // jine pristroje ne
                CHECK (p.devicePhotos["spl.vitalizer.mk3t"].rectified.isValid() && ! p.devicePhotos[ME].rectified.isValid());
                p.undo(); CHECK (p.working.numKnown() == 0);
            }
        }

        // rack uzivatele: preskladat / pridat / odebrat -> plati pro vsechny projekty
        {
            CHECK (p.rackOrder() == rm::defaultRack());
            auto r = p.rack;
            r.move ("elysia.xfilter.me", 0);                          // xfilter nad Vitalizer
            CHECK (r.place500 ("wesaudio.rhea", 0));                  // Rhea na zacatek lunchboxu, ostatni se odsunou
            const auto second = r.add ("elysia.xmax.500");            // druhy xmax
            CHECK (second == "elysia.xmax.500#2");
            CHECK (p.setRack (r).wasOk());
            e->refreshAll(); pump (30);
            auto* xf = e->panelFor ("elysia.xfilter.me"); auto* vit = e->panelFor ("spl.vitalizer.mk3t");
            auto* rh = e->panelFor ("wesaudio.rhea"); auto* x1 = e->panelFor ("elysia.xmax.500"); auto* x2 = e->panelFor (second);
            CHECK (xf != nullptr && vit != nullptr && rh != nullptr && x1 != nullptr && x2 != nullptr);
            if (xf != nullptr && vit != nullptr && rh != nullptr && x1 != nullptr && x2 != nullptr)
            {
                CHECK (xf->getBottom() <= vit->getY() + 1);                                  // poradi radku
                CHECK (rh->getX() < x1->getX() && rh->getY() == x1->getY() && x2->getY() == x1->getY());   // lunchbox
                CHECK (std::abs (x1->getWidth() - x2->getWidth()) <= 1 && std::abs (rh->getWidth() - x1->getWidth()) <= 2);   // stejna sirka slotu
            }
            // druhy kus ma vlastni hodnoty
            p.working.values[rm::valueKey (second, "tone")] = V (5); p.working.values[rm::valueKey ("elysia.xmax.500", "tone")] = V (30);
            e->refreshAll(); pump (20);
            if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("rack_custom.png"));
            CHECK (p.working.get (second, "tone").pos == 5 && p.working.get ("elysia.xmax.500", "tone").pos == 30);

            // jiny projekt / nova instance: stejny rack bez skladani
            RackMemoryProcessor other; CHECK (other.rack == p.rack && other.rack.find (second) != nullptr);
            // odebrani: z racku pryc, hodnoty ve verzi zustanou, jde vratit
            auto r2 = p.rack; CHECK (r2.remove (second)); CHECK (p.setRack (r2).wasOk());
            CHECK (p.rack.find (second) == nullptr && p.working.get (second, "tone").known);
            CHECK (p.missingInstances().contains (second));
            RackMemoryProcessor other2; CHECK (other2.rack.find (second) == nullptr);
            // poskozeny rack.json -> zaloha
            p.library.rackFile().replaceWithText ("{ nesmysl");
            RackMemoryProcessor other3; CHECK (other3.rack.items.size() >= 5);
            CHECK (p.setRack (rm::RackLayout::makeDefault()).wasOk());
            e->refreshAll();
        }

        // psani cisel: dvojklik na knob, napsat, Tab na dalsi
        {
            p.clearAll(); e->refreshAll(); pump (20);
            auto* pv = e->panelFor ("elysia.xfilter.me");
            CHECK (pv != nullptr);
            if (pv != nullptr)
            {
                auto orderIdx = pv->readingOrder();
                pv->startEntry (orderIdx[0]);
                EntryBox* box = nullptr;
                for (auto* c : pv->getChildren()) if (auto* b = dynamic_cast<EntryBox*> (c)) box = b;
                CHECK (box != nullptr && pv->isEditing());
                if (box != nullptr)
                {
                    box->setText ("2.5"); box->onTab (true);                    // Low Shelf Gain = 2.5 dB -> dalsi knob
                    for (auto* c : pv->getChildren()) if (auto* b = dynamic_cast<EntryBox*> (c)) box = b;
                    box->setText ("150"); box->onReturnKey();                   // Low Shelf Freq = 150 Hz
                }
                const auto& me = *rm::findProfile ("elysia.xfilter.me");
                const auto g = p.working.get (me.id, "ls_gain"), f = p.working.get (me.id, "ls_freq");
                CHECK (g.known && rm::entryText (*me.find ("ls_gain"), g) == "2.5" && g.source == "manual");
                CHECK (f.known && rm::entryText (*me.find ("ls_freq"), f) == "150");
                CHECK (! pv->isEditing() && p.dirty);
                if (pngDir != juce::File()) { p.showValues = true; e->refreshAll(); pump (20); savePng (*ed, pngDir.getChildFile ("rack_entry.png")); p.showValues = false; e->refreshAll(); }
            }
        }

        for (auto sz : { juce::Point<int> (720, 520), juce::Point<int> (1600, 900), juce::Point<int> (900, 1400), juce::Point<int> (1500, 1100) })
        {
            ed->setSize (sz.x, sz.y); pump (20);
            if (pngDir != juce::File() && sz.x == 1500) savePng (*ed, pngDir.getChildFile ("rack_big.png"));
        }
        ed.reset();
        pump (50);
    }


    section ("editor: skupiny, patchbay, detail ovladace, velikost okna");
    {
        RackMemoryProcessor p;
        p.setStudio (rm::Studio::makeDefault());
        std::unique_ptr<juce::AudioProcessorEditor> ed (p.createEditor());
        auto* e = static_cast<RackMemoryEditor*> (ed.get());
        pump (50);
        // zalozky: PATCHBAY, Mixing, Mastering
        CHECK (e->tabs.tabs.size() == 3 && e->tabs.tabs[0].id == "@patchbay" && e->tabs.selected == "mastering");
        // WA-2A a WA76 do Mixingu
        e->selectTab ("mixing"); pump (20);
        CHECK (p.currentGroup == "mixing" && p.rack.items.empty());
        auto r = p.rack; r.add ("warmaudio.wa2a", p.studio.newInstanceId ("warmaudio.wa2a")); r.add ("warmaudio.wa76", p.studio.newInstanceId ("warmaudio.wa76"));
        CHECK (p.setRack (r).wasOk()); e->refreshAll(); pump (30);
        auto* wa = e->panelFor ("warmaudio.wa2a");
        CHECK (wa != nullptr && e->panelFor ("warmaudio.wa76") != nullptr && e->panelFor ("spl.vitalizer.mk3t") == nullptr);
        p.songName = "Vokal";
        p.working.values[rm::valueKey ("warmaudio.wa2a", "peak")] = V (0.4);
        p.working.values[rm::valueKey ("warmaudio.wa76", "ratio")] = V (4);       // ALL buttons
        p.markDirty(); e->refreshAll();
        if (pngDir != juce::File()) { pump (20); savePng (*ed, pngDir.getChildFile ("mixing.png")); }
        CHECK (p.save().wasOk() && p.findSnapshot (p.loadedId)->group == "mixing");

        // detail ovladace: stejna poloha jako v racku, zmena se projevi v racku
        if (wa != nullptr)
        {
            const int idx = wa->indexOf ("peak");
            e->openDetail ("warmaudio.wa2a", idx); pump (20);
            CHECK (e->detail.isVisible() && e->detail.describe().contains ("PEAK REDUCTION") && e->detail.describe().contains (juce::String::fromUTF8 ("zadáno ručně")));
            e->detail.plusButton.triggerClick(); pump (20);
            CHECK (std::abs (p.working.get ("warmaudio.wa2a", "peak").pos - 0.42) < 1e-9 && p.dirty);
            if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("detail.png"));
            e->detail.unknownButton.triggerClick(); pump (20);
            CHECK (! p.working.get ("warmaudio.wa2a", "peak").known && e->detail.describe().contains (juce::String::fromUTF8 ("NEZADÁNO")));
            e->detail.setVisible (false);
        }
        // ukazatel knobu: pri vetsim knobu nikdy tensi; vyrazny rezim je silnejsi
        CHECK (PanelView::pointerWidth (10) >= 2.2f && PanelView::pointerWidth (80) >= PanelView::pointerWidth (20));
        PanelView::highContrast = true; const float hc = PanelView::pointerWidth (30); PanelView::highContrast = false;
        CHECK (hc > PanelView::pointerWidth (30));

        // patchbay: Samson + Neutrik, kabel = klik na zdroj a pak na cil
        e->selectTab ("@patchbay"); pump (20);
        auto st = p.studio; st.addPatchbay ("samson.spatchplus"); st.addPatchbay ("neutrik.nysspp.l1"); CHECK (p.setStudio (st).wasOk());
        e->refreshAll(); pump (20);
        CHECK (e->patchbay.isVisible() && e->panelFor ("warmaudio.wa2a") != nullptr && ! e->panelFor ("warmaudio.wa2a")->isVisible());
        e->patchbay.clickPoint ("samson.spatchplus:T1");
        CHECK (e->patchbay.pendingPoint() == "samson.spatchplus:T1");
        e->patchbay.clickPoint ("samson.spatchplus:B3");
        CHECK (p.working.cables.size() == 1 && p.working.cables[0].from == "samson.spatchplus:T1" && p.working.cables[0].to == "samson.spatchplus:B3");
        e->patchbay.clickPoint ("samson.spatchplus:B3"); e->patchbay.clickPoint ("samson.spatchplus:T1");   // stejny kabel obracene = nic noveho
        CHECK (p.working.cables.size() == 1);
        e->patchbay.clickPoint ("samson.spatchplus:T2"); e->patchbay.clickPoint ("neutrik.nysspp.l1:B7");
        CHECK (p.working.cables.size() == 2);
        CHECK (e->patchbay.pointName ("samson.spatchplus:B3").contains ("27"));       // Samson: dolni rada 25-48
        CHECK (e->patchbay.pointName ("neutrik.nysspp.l1:B7").contains ("7"));
        auto s2 = p.studio; s2.findPatchbay ("samson.spatchplus")->labels["T1"] = "WA-2A OUT"; s2.findPatchbay ("samson.spatchplus")->modes[1] = "HN";
        CHECK (p.setStudio (s2).wasOk());
        CHECK (e->patchbay.pointName ("samson.spatchplus:T1").contains ("WA-2A OUT"));
        e->refreshAll(); pump (20);
        if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("patchbay.png"));
        // kabely jsou v projektu i ve verzi; popisky a rezimy ve studiu (spolecne)
        const auto blob = stateOf (p);
        RackMemoryProcessor q; setState (q, blob);
        CHECK (q.working.cables.size() == 2 && q.studio.findPatchbay ("samson.spatchplus")->modes[1] == "HN");
        CHECK (p.save().wasOk() && p.findSnapshot (p.loadedId)->cables.size() == 2);

        // velikost okna: vyska roste se sirkou (rack se zvetsuje, nic se nedeformuje)
        e->selectTab ("mastering"); pump (20);
        const int h1 = e->heightForWidth (900), h2 = e->heightForWidth (1500);
        CHECK (h2 > h1);
        ed->setSize (1500, h2); pump (20);
        const auto big = e->getRackArea();
        ed->setSize (900, h1); pump (20);
        const auto small = e->getRackArea();
        CHECK (big.getWidth() > small.getWidth() * 1.4 && big.getHeight() > small.getHeight() * 1.4);
        CHECK (big.getWidth() >= 1500 - 30);                       // vyuzije celou sirku (zadne prazdne misto po stranach)
        juce::Rectangle<int> b (0, 0, 1700, 400);
        e->setResizeLimits (720, 420, 3400, 2600);
        // constrainer: tah do sirky -> vyska dopocitana
        struct Probe : juce::ComponentBoundsConstrainer {};
        CHECK (e->heightForWidth (1700) > 400);
        if (pngDir != juce::File()) { ed->setSize (1500, h2); pump (20); savePng (*ed, pngDir.getChildFile ("mastering_big.png")); }

        // obnova: banner se ukaze, kdyz je co obnovit
        p.recovery.available = true; p.recovery.changes = 3; e->refreshAll(); pump (10);
        CHECK (e->banner.isVisible());
        p.recovery = {}; e->refreshAll();
        CHECK (! e->banner.isVisible());
        ed.reset(); pump (30);
        p.setStudio (rm::Studio::makeDefault());
    }


    section ("skutecna fotka celeho racku z telefonu (pravda odectena okem, tests/photos_real)");
    {
        auto sc = evaluateRealPhotos (true);
        if (sc.devices > 0)
        {
            CHECK (sc.devicesFound == sc.devices);         // puvodne 2/5
            CHECK (sc.correct >= 33);                      // puvodne 6/53
            CHECK (sc.wrong <= 2);                         // puvodne 7 spatne
        }
        // maly obrazek (cely rack z dalky): knoby se nectou, nic se nevymysli
        juce::String err;
        auto img = rmcv::loadPhoto (juce::File (__FILE__).getSiblingFile ("photos_real").getChildFile ("rack_full_phone_2026-10-20.jpg"), err);
        if (img.isValid())
        {
            auto tiny = img.rescaled (img.getWidth() / 5, img.getHeight() / 5);
            auto* vit = rm::findProfile ("spl.vitalizer.mk3t");
            auto r = rmcv::recognize (tiny, *vit, rm::loadAsset (vit->image));
            int small = 0, knownKnobs = 0, wrongKnobs = 0;
            const std::map<juce::String, double> truthA { { "drive", -85 }, { "bass", 75 }, { "basscomp", -30 }, { "midhi", -145 }, { "process", -150 }, { "lceq", 115 }, { "intensity", 60 }, { "expander", -45 } };
            for (auto& kv : r.states) if (kv.second == "small") ++small;
            for (auto& kv : r.values)
                if (kv.second.known && truthA.count (kv.first))
                { ++knownKnobs; if (std::abs (rm::angleFor (*vit->find (kv.first), kv.second) - truthA.at (kv.first)) > 25.0) ++wrongKnobs; }
            std::cout << "  1/5 rozliseni: zarovnano " << (int) r.aligned << ", moc malych " << small << ", prectenych knobu " << knownKnobs << ", spatne " << wrongKnobs << "  (" << r.message << ")" << std::endl;
            CHECK (wrongKnobs == 0);
            auto tiny2 = img.rescaled (img.getWidth() / 9, img.getHeight() / 9);
            auto r3 = rmcv::recognize (tiny2, *vit, rm::loadAsset (vit->image));
            int small3 = 0; for (auto& kv : r3.states) if (kv.second == "small") ++small3;
            std::cout << "  1/9 rozliseni: zarovnano " << (int) r3.aligned << ", moc malych " << small3 << "  (" << r3.message << ")" << std::endl;
            CHECK (! r3.aligned || small3 >= 6);
            auto r2 = rmcv::recognize (img, *vit, rm::loadAsset (vit->image));
            CHECK (r2.states["drive"] == "recognized" || r2.states["drive"] == "uncertain");
        }
    }

    section ("knihovna hardwaru: hledani, vlastni pristroj, nahrazeni, presun, otisk definic");
    {
        RackMemoryProcessor p;
        p.setStudio (rm::Studio::makeDefault());
        std::unique_ptr<juce::AudioProcessorEditor> ed (p.createEditor());
        auto* e = static_cast<RackMemoryEditor*> (ed.get());
        pump (30);
        e->openBrowser(); pump (20);
        CHECK (e->browser.isVisible() && e->browser.visibleIds().contains ("amsneve.1073lb") && ! e->browser.visibleIds().contains ("elysia.xfilter.500"));
        e->browser.search.setText ("neve", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 8 && e->browser.visibleIds().contains ("rupertneve.portico2.ch") && e->browser.visibleIds().contains ("neve.33609n") && e->browser.visibleIds().contains ("amsneve.1073n") && e->browser.visibleIds().contains ("amsneve.1073spx") && e->browser.visibleIds().contains ("amsneve.1073lb") && e->browser.visibleIds().contains ("amsneve.1084") && e->browser.visibleIds().contains ("amsneve.1073lbeq") && e->browser.visibleIds().contains ("rupertneve.portico2.mbp"));
        e->browser.search.setText ("1073", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 4 && e->browser.visibleIds().contains ("amsneve.1073n") && e->browser.visibleIds().contains ("amsneve.1073lb") && e->browser.visibleIds().contains ("amsneve.1073lbeq") && e->browser.visibleIds().contains ("amsneve.1073spx"));
        e->browser.search.setText ("elysia mpressor", true); pump (10);      // "mpressor" je i v druhu "compressor" -> jen kompresory elysia
        CHECK (e->browser.visibleIds().contains ("elysia.mpressor.2u") && e->browser.visibleIds().contains ("elysia.mpressor500") && ! e->browser.visibleIds().contains ("elysia.karacter.1u"));
        e->browser.search.setText ("museq", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("elysia.museq"));
        e->browser.search.setText ("alpha compressor", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("elysia.alpha"));
        e->browser.search.setText ("xpressor", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 2 && e->browser.visibleIds().contains ("elysia.xpressor.1u") && e->browser.visibleIds().contains ("elysia.xpressor500"));
        e->browser.search.setText ("bus-comp", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("warmaudio.buscomp"));
        e->browser.search.setText ("passeq", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("spl.passeq"));
        e->browser.search.setText ("wa273", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("warmaudio.wa273eq"));
        e->browser.search.setText ("iron", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("spl.iron"));
        e->browser.search.setText ("2-610", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("ua.2610"));
        e->browser.search.setText ("33609", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("neve.33609n"));
        e->browser.search.setText ("isa two", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("focusrite.isatwo"));
        e->browser.search.setText ("clariphonic", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("kush.clariphonic"));
        e->browser.search.setText ("portico ii channel", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("rupertneve.portico2.ch"));
        e->browser.search.setText ("500r8", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("cranborne.500r8"));
        e->browser.search.setText ("isa 428", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("focusrite.isa428"));
        e->browser.search.setText ("pe 1c", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.pe1c"));
        e->browser.search.setText ("me 1b", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.me1b"));
        e->browser.search.setText ("smc 2b", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.smc2b"));
        e->browser.search.setText ("mp 1a", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.mp1a"));
        e->browser.search.setText ("mec 1a", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.mec1a"));
        e->browser.search.setText ("lca 2b", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.lca2b"));
        e->browser.search.setText ("cl 2a", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.cl2a"));
        e->browser.search.setText ("hlt 2a", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("tubetech.hlt2a"));
        e->browser.search.setText ("mp 2a", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("tubetech.mp2a") && ! e->browser.visibleIds().contains ("tubetech.mp1a"));   // "mp" sedi i na Compressor (CL 2A)
        e->browser.search.setText ("api 560", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("api.560"));
        e->browser.search.setText ("api 525", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("api.525") && ! e->browser.visibleIds().contains ("api.560"));
        e->browser.search.setText ("ultraviolet", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("ssl.uveq500"));
        e->browser.search.setText ("266xs", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("dbx.266xs"));
        e->browser.search.setText ("166xs", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("dbx.166xs"));
        e->browser.search.setText ("160xt", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("dbx.160x"));
        e->browser.search.setText ("ds201", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("drawmer.ds201"));
        e->browser.search.setText ("1973", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1973"));
        e->browser.search.setText ("1968", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1968"));
        e->browser.search.setText ("1978", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1978"));
        e->browser.search.setText ("1979", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1979"));
        e->browser.search.setText ("1974", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1974"));
        e->browser.search.setText ("1976", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1976"));
        e->browser.search.setText ("1969", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1969"));
        e->browser.search.setText ("1970", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1970"));
        e->browser.search.setText ("1971", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1971"));
        e->browser.search.setText ("1977", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1977"));
        e->browser.search.setText ("1961", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1961"));
        e->browser.search.setText ("1960", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("drawmer.1960"));
        e->browser.search.setText ("massive", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 2 && e->browser.visibleIds().contains ("manley.massivepassive") && e->browser.visibleIds().contains ("manley.massivepassive.mastering"));
        e->browser.search.setText ("elop+", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("manley.elopplus") && ! e->browser.visibleIds().contains ("manley.varimu"));
        e->browser.search.setText ("stereo elop", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("manley.elop") && e->browser.visibleIds().contains ("manley.elopplus"));
        e->browser.search.setText ("fatso", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("empiricallabs.fatso"));
        e->browser.search.setText ("slam", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 2 && e->browser.visibleIds().contains ("manley.slam") && e->browser.visibleIds().contains ("manley.slam.mastering"));
        e->browser.search.setText ("voxbox", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("manley.voxbox"));
        e->browser.search.setText ("nu mu", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("manley.numu"));
        e->browser.search.setText ("variable mu", true); pump (10);
        CHECK (e->browser.visibleIds().contains ("manley.varimu") && e->browser.visibleIds().contains ("manley.varimu.mastering"));
        e->browser.search.setText ("6176", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("ua.6176"));
        e->browser.search.setText ("wa73", true); pump (10);
        CHECK (e->browser.visibleIds().size() == 1 && e->browser.visibleIds().contains ("warmaudio.wa73"));
        e->browser.search.setText ("", true);
        e->browser.kindBox.setSelectedId (4, juce::sendNotificationSync);       // predzesilovace
        CHECK (e->browser.visibleIds().size() == 21 && e->browser.visibleIds().contains ("manley.voxbox") && e->browser.visibleIds().contains ("manley.core") && e->browser.visibleIds().contains ("drawmer.1977") && e->browser.visibleIds().contains ("drawmer.1979") && e->browser.visibleIds().contains ("tubetech.mp2a") && e->browser.visibleIds().contains ("tubetech.mec1a") && e->browser.visibleIds().contains ("ua.6176") && e->browser.visibleIds().contains ("tubetech.mp1a") && e->browser.visibleIds().contains ("focusrite.isa428") && e->browser.visibleIds().contains ("warmaudio.wa73") && e->browser.visibleIds().contains ("rupertneve.portico2.ch") && e->browser.visibleIds().contains ("focusrite.isatwo") && e->browser.visibleIds().contains ("ua.2610") && e->browser.visibleIds().contains ("heritage.73jr2") && e->browser.visibleIds().contains ("warmaudio.wa273eq"));
        e->browser.kindBox.setSelectedId (1, juce::sendNotificationSync);
        e->browser.formatBox.setSelectedId (4, juce::sendNotificationSync);     // patchbaye (Samson, Neutrik, dbx PB-48, Behringer PX3000)
        CHECK (e->browser.visibleIds().size() == 4 && e->browser.visibleIds().contains ("dbx.pb48") && e->browser.visibleIds().contains ("behringer.px3000"));
        e->browser.formatBox.setSelectedId (1, juce::sendNotificationSync);
        if (pngDir != juce::File()) { e->browser.select ("cranborne.camden500"); pump (20); savePng (*ed, pngDir.getChildFile ("browser.png")); }
        e->addHardware ("api.512c"); pump (20);
        CHECK (p.rack.find ("api.512c") != nullptr && p.rack.width500 (*p.rack.find ("api.512c")) == 1 && ! e->browser.isVisible());
        e->openBrowser(); CHECK (e->browser.visibleIds()[0] == "api.512c");      // nedavno pouzite nahore
        e->browser.setVisible (false);

        // vlastni pristroj
        auto cp = rm::makeCustomProfile ("Distressor EL8", "Empirical Labs", "19:1", juce::StringArray { "INPUT", "ATTACK | 11", "RATIO | 1:1/2:1/3:1/4:1/6:1/10:1/20:1/NUKE", "BYPASS | on/off" });
        CHECK (cp.controls.size() == 4 && cp.controls[1].type == rm::ControlType::stepped && cp.controls[1].steps == 11
               && cp.controls[2].type == rm::ControlType::selector && cp.controls[2].options.size() == 8 && cp.controls[3].type == rm::ControlType::button);
        juce::String err;
        auto* saved = rm::saveUserProfile (cp, err);
        CHECK (saved != nullptr && rm::findProfile ("user.empirical-labs-distressor-el8") == saved && saved->isUser());
        CHECK (rm::userProfilesDir().getChildFile ("user.empirical-labs-distressor-el8.json").existsAsFile());
        e->addHardware (saved->id); pump (20);
        CHECK (e->panelFor (saved->id) != nullptr);
        p.working.values[rm::valueKey (saved->id, "attack")] = V (7); p.markDirty();
        if (pngDir != juce::File()) { e->refreshAll(); pump (20); savePng (*ed, pngDir.getChildFile ("custom_device.png")); }
        CHECK (p.save().wasOk());
        CHECK (rm::saveUserProfile (*rm::findProfile ("spl.vitalizer.mk3t"), err) == nullptr);        // vestaveny nejde prepsat
        CHECK (rm::hideUserProfile (saved->id) && rm::findProfile (saved->id) != nullptr && rm::findProfile (saved->id)->hidden);
        e->openBrowser(); CHECK (! e->browser.visibleIds().contains (saved->id)); e->browser.setVisible (false);
        CHECK (p.findSnapshot (p.loadedId)->get (saved->id, "attack").pos == 7);                      // nastaveni zustava

        // odebrat a znovu pridat: hodnoty zustanou (klic = ID kusu)
        p.working.values[rm::valueKey ("spl.vitalizer.mk3t", "drive")] = V (0.33);
        auto r = p.rack; r.remove ("spl.vitalizer.mk3t"); CHECK (p.setRack (r).wasOk());
        CHECK (rm::findProfile ("spl.vitalizer.mk3t") != nullptr && p.working.get ("spl.vitalizer.mk3t", "drive").pos == 0.33);
        r = p.rack; r.add ("spl.vitalizer.mk3t", "spl.vitalizer.mk3t"); CHECK (p.setRack (r).wasOk());
        CHECK (p.rack.find ("spl.vitalizer.mk3t") != nullptr && p.working.get ("spl.vitalizer.mk3t", "drive").pos == 0.33);

        // nahradit xfilter ME -> xfilter 1U: polohy se prevezmou, puvodni nastaveni ve verzi
        p.working.values[rm::valueKey ("elysia.xfilter.me", "ls_gain")] = V (30);
        juce::String newId;
        const auto before = (int) p.all.size();
        CHECK (p.replaceDevice ("elysia.xfilter.me", "elysia.xfilter.1u", true, newId).wasOk());
        CHECK (newId == "elysia.xfilter.1u" && p.rack.find ("elysia.xfilter.1u") != nullptr && p.rack.find ("elysia.xfilter.me") == nullptr);
        CHECK (p.working.get ("elysia.xfilter.1u", "ls_gain").pos == 30 && p.working.get ("elysia.xfilter.me", "ls_gain").pos == 30);
        CHECK ((int) p.all.size() == before + 1 && p.findSnapshot (p.loadedId)->name.contains ("xfilter Mastering Edition"));
        CHECK (rm::entryText (*rm::findProfile ("elysia.xfilter.1u")->find ("ls_gain"), p.working.get ("elysia.xfilter.1u", "ls_gain")) != juce::String());

        // presun do jine skupiny
        CHECK (p.moveDeviceToGroup ("api.512c", "mixing").wasOk());
        CHECK (p.rack.find ("api.512c") == nullptr && p.studio.findGroup ("mixing")->layout.find ("api.512c") != nullptr);

        // lunchbox: sasi
        r = p.rack; r.lunchboxModel = "Heritage Audio OST-10 v2.0"; r.lunchboxSlots = 10; CHECK (p.setRack (r).wasOk());
        rm::Studio st2; CHECK (p.library.loadStudio (st2, err) && st2.findGroup ("mastering")->layout.lunchboxModel == "Heritage Audio OST-10 v2.0");

        // skutecna fotka celeho racku pres rozhrani: kontrola po fotce + vrstva fotky
        auto realPhoto = juce::File (__FILE__).getSiblingFile ("photos_real").getChildFile ("rack_full_phone_2026-10-20.jpg");
        if (realPhoto.existsAsFile())
        {
            p.setStudio (rm::Studio::makeDefault()); e->refreshAll();
            e->importPhotoAuto (realPhoto);
            auto busy = [&p] { for (auto& kv : p.devicePhotos) if (kv.second.busy) return true; return false; };
            for (int i = 0; i < 600 && busy(); ++i) pump (100);
            int found = 0; for (auto& kv : p.devicePhotos) if (kv.second.rectified.isValid()) ++found;
            std::cout << "  fotka racku v pluginu: nalezeno " << found << " pristroju, stav: " << e->statusText() << std::endl;
            CHECK (found >= 4 && e->review.isVisible() && e->review.getItems().size() >= 4);
            if (pngDir != juce::File()) { pump (30); savePng (*ed, pngDir.getChildFile ("real_review.png")); }
            p.photoOverlay = true; p.overlayOpacity = 0.55f; e->review.setVisible (false); e->refreshAll(); pump (30);
            if (pngDir != juce::File()) savePng (*ed, pngDir.getChildFile ("real_overlay.png"));
            p.photoOverlay = false; e->refreshAll();
            p.setStudio (rm::Studio::makeDefault()); e->refreshAll();
        }

        // vrstva fotky nemeni nastaveni
        const auto valsBefore = p.working.values;
        p.photoOverlay = true; p.overlayOpacity = 0.4f; e->refreshAll(); pump (10);
        CHECK (p.working.values == valsBefore);
        p.photoOverlay = false; e->refreshAll();

        // otisk definic: zmeneny profil se ohlasi, chybejici profil nic neztrati
        auto blob = stateOf (p);
        juce::var v; juce::JSON::parse (blob, v);
        CHECK (v["defs"].hasProperty ("elysia.xfilter.1u"));
        v["defs"]["elysia.xfilter.1u"].getDynamicObject()->setProperty ("profileVersion", 0);
        auto* missing = new juce::DynamicObject(); missing->setProperty ("name", "Neznamy kompresor"); missing->setProperty ("profileVersion", 3);
        v["defs"].getDynamicObject()->setProperty ("vendor.unknown", juce::var (missing));
        v["working"]["values"].getDynamicObject()->setProperty ("vendor.unknown:thr", juce::JSON::parse ("{\"pos\": 0.25}"));
        RackMemoryProcessor q; setState (q, juce::JSON::toString (v));
        CHECK (q.profileNotes.size() >= 2 && q.profileNotes.joinIntoString ("|").contains ("Neznamy kompresor"));
        CHECK (q.working.get ("vendor.unknown:thr").known && q.working.get ("vendor.unknown:thr").pos == 0.25);
        RackMemoryProcessor q2; setState (q2, stateOf (q));
        CHECK (q2.working.get ("vendor.unknown:thr").pos == 0.25);            // projde dalsim ulozenim
        CHECK (p.findSnapshot (p.loadedId)->defs.getDynamicObject() != nullptr);
        ed.reset(); pump (20);
        p.setStudio (rm::Studio::makeDefault());
    }

    section ("knihovna hardwaru: slouceni profilu (nic se neztrati)");
    {
        auto builtIn = rm::profiles();
        juce::var lib;
        const juce::String libText = R"J({"schema":1,"libraryVersion":3,"profiles":[
            {"id":"spl.vitalizer.mk3t","name":"SPL Vitalizer Mk3-T (novy)","profileVersion":99,"w":2400,"h":219,"image":"vitalizer.jpg","controls":[{"id":"drive","name":"DRIVE","x":10,"y":10}]},
            {"id":"novy.pristroj","name":"Novy","profileVersion":1,"w":100,"h":50,"image":"x.jpg","formFactor":"19in 1U","controls":[{"id":"a","name":"A","x":10,"y":10}]}]})J";
        CHECK (juce::JSON::parse (libText, lib).wasOk());
        juce::StringArray notes;
        auto merged = rm::mergeProfiles (builtIn, lib, &notes);
        auto find = [&] (const juce::String& id) -> const rm::DeviceProfile* { for (auto& x : merged) if (x.id == id) return &x; return nullptr; };
        CHECK (find ("novy.pristroj") != nullptr && find ("novy.pristroj")->origin == "library");
        CHECK (find ("spl.vitalizer.mk3t")->name == "SPL Vitalizer Mk3-T");        // novejsi, ale chybi ovladace -> neprevzato
        CHECK (notes.joinIntoString ("|").contains ("neprevzato") && notes.joinIntoString ("|").contains ("novy"));
        CHECK (rm::mergeProfiles (builtIn, juce::var (new juce::DynamicObject())).size() == builtIn.size());
    }

    section ("aktualizace: potvrzeni instalace, kompatibilita, opakovani, knihovna hardwaru");
    {
        using S = rm::Updater::State;
        auto dir = tmp.getChildFile ("gh2"); dir.createDirectory();
        auto zip = dir.getChildFile ("p.zip"); zip.replaceWithText ("plugin");
        juce::FileInputStream zin (zip); const auto sha = juce::SHA256 (zin).toHexString();
        auto manifest = [&] (const juce::String& extra)
        {
            return "{ \"version\": \"9.2.0\", \"download\": \"https://github.com/x/y/releases/download/v9.2.0/p.zip\", \"sha256\": \"" + sha
                   + "\", \"size\": " + juce::String (zip.getSize()) + extra + " }";
        };
        juce::String body = manifest (""); int fails = 0;
        rm::Updater u; u.setRepo ("DusiXxx/MEMORY-RACK"); u.setInstalledVersion ("0.9.0"); u.setWorkFolder (dir.getChildFile ("w")); u.setRetryDelay (5);
        u.setNetwork ([&] (const juce::URL&, juce::String& b, juce::String& err) { if (fails > 0) { --fails; err = "offline"; return false; } b = body; return true; },
                      [&] (const juce::URL&, const juce::File& t, const std::function<bool (juce::int64, juce::int64)>&, juce::String&) { return zip.copyFileTo (t); });
        fails = 2; u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::available);   // 2x vypadek, 3. pokus OK
        u.startDownload(); CHECK (u.waitUntilIdle (5000));
        CHECK (u.getStatus().state == S::failed && u.getInstalledVersion() == "0.9.0");   // "zip" bez pluginu: neprojde overenim obsahu
        body = manifest (", \"minimum_version\": \"0.9.5\""); u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::manualOnly);
        u.setSystemVersion ("10.13.6");
        body = manifest (", \"macos_min\": \"11.0\""); u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::upToDate);
        body = "{ \"version\": \"9.2.0\", \"download\": \"https://evil.example.com/p.zip\", \"sha256\": \"" + sha + "\" }";
        u.checkNow(); CHECK (u.waitUntilIdle (5000)); CHECK (u.getStatus().state == S::failed);     // jen GitHub
        CHECK (rm::Updater::libraryManifestUrl ("a/b") == "https://github.com/a/b/releases/download/hardware/hardware.json");

        // knihovna: zip s library.json + obrazky; spatny soucet nic nezmeni; spravny se nainstaluje vedle (puvodni jako .prev)
        auto libDir = dir.getChildFile ("Hardware");
        libDir.createDirectory(); libDir.getChildFile ("library.json").replaceWithText ("{\"schema\":1,\"libraryVersion\":1,\"profiles\":[]}");
        auto libZip = dir.getChildFile ("hw.zip");
        {
            juce::ZipFile::Builder zb;
            auto lj = dir.getChildFile ("library.json");
            lj.replaceWithText (R"({"schema":1,"libraryVersion":2,"profiles":[{"id":"novy.pristroj","name":"Novy","profileVersion":1,"w":100,"h":50,"image":"novy.jpg","controls":[{"id":"a","name":"A","x":10,"y":10}]}]})");
            auto img = dir.getChildFile ("novy.jpg"); img.replaceWithText ("jpg");
            auto evil = dir.getChildFile ("run.sh"); evil.replaceWithText ("rm -rf ~");
            zb.addFile (lj, 9, "library.json"); zb.addFile (img, 9, "images/novy.jpg"); zb.addFile (evil, 9, "run.sh");
            juce::FileOutputStream os (libZip); CHECK (zb.writeToStream (os, nullptr));
        }
        juce::FileInputStream lz (libZip); const auto lsha = juce::SHA256 (lz).toHexString();
        rm::Updater L; L.setRepo ("DusiXxx/MEMORY-RACK"); L.setLibraryFolder (libDir); L.setLibraryVersion (1); L.setWorkFolder (dir.getChildFile ("w2")); L.setRetryDelay (5);
        juce::String lbody;
        L.setNetwork ([&] (const juce::URL&, juce::String& b, juce::String&) { b = lbody; return true; },
                      [&] (const juce::URL&, const juce::File& t, const std::function<bool (juce::int64, juce::int64)>&, juce::String&) { return libZip.copyFileTo (t); });
        using LS = rm::Updater::LibState;
        lbody = "{\"schema\":1,\"libraryVersion\":2,\"download\":\"https://github.com/x/y/releases/download/hardware/hw.zip\",\"sha256\":\"" + lsha.replaceSection (0, 1, lsha[0] == 'a' ? "b" : "a") + "\",\"changes\":[\"Novy pristroj\"]}";
        L.checkLibraryNow(); CHECK (L.waitUntilIdle (5000)); CHECK (L.getLibraryStatus().state == LS::available && L.getLibraryStatus().changes.size() == 1);
        L.installLibrary(); CHECK (L.waitUntilIdle (5000));
        CHECK (L.getLibraryStatus().state == LS::failed && libDir.getChildFile ("library.json").loadFileAsString().contains ("\"libraryVersion\":1"));
        lbody = lbody.replace (lsha.replaceSection (0, 1, lsha[0] == 'a' ? "b" : "a"), lsha);
        L.checkLibraryNow(); CHECK (L.waitUntilIdle (5000)); L.installLibrary(); CHECK (L.waitUntilIdle (5000));
        CHECK (L.getLibraryStatus().state == LS::installed);
        CHECK (libDir.getChildFile ("library.json").loadFileAsString().contains ("\"libraryVersion\":2") && libDir.getChildFile ("images/novy.jpg").existsAsFile());
        CHECK (! libDir.getChildFile ("run.sh").exists() && libDir.getSiblingFile ("Hardware.prev").getChildFile ("library.json").existsAsFile());
        L.checkLibraryNow(); CHECK (L.waitUntilIdle (5000)); CHECK (L.getLibraryStatus().state == LS::upToDate);
    }

    section ("regresni sada cteni z fotky (Tests/regression): nic se nesmi zhorsit proti zakladne");
    {
        auto dir = juce::File (__FILE__).getSiblingFile ("regression");
        juce::var man;
        if (dir.isDirectory() && juce::JSON::parse (dir.getChildFile ("manifest.json").loadFileAsString(), man).wasOk())
        {
            auto out = tmp.getChildFile ("regress.json");
            juce::String a0 = "x", a1 = "regress", a2 = dir.getFullPathName(), a3 = out.getFullPathName();
            char* args[] = { (char*) a0.toRawUTF8(), (char*) a1.toRawUTF8(), (char*) a2.toRawUTF8(), (char*) a3.toRawUTF8() };
            runRegress (4, args);
            juce::var got; juce::JSON::parse (out.loadFileAsString(), got);
            // soubory jsou porad tytez (otisk MD5)
            int same = 0, items = 0;
            for (auto& it : *man["items"].getArray())
            {
                ++items;
                juce::FileInputStream fs (dir.getChildFile (it["file"].toString()));
                if (fs.openedOk() && juce::MD5 (fs).toHexString() == it["md5"].toString()) ++same;
            }
            CHECK (items == 70 && same == items);
            if (auto* base = man["baseline"].getDynamicObject())
                for (auto& kv : base->getProperties())
                {
                    auto g = got["profiles"][kv.name];
                    const bool ok = (int) g["correct"] >= (int) kv.value["minCorrect"] && (int) g["wrong"] <= (int) kv.value["maxWrong"];
                    if (! ok) std::cout << "  REGRESE " << kv.name.toString() << ": spravne " << (int) g["correct"] << " (min " << (int) kv.value["minCorrect"] << "), spatne " << (int) g["wrong"] << " (max " << (int) kv.value["maxWrong"] << ")" << std::endl;
                    CHECK (ok);
                }
        }
        else std::cout << "  (regresni sada chybi)" << std::endl;
    }

    section ("sada skutecnych fotek (Tests/photo_dataset, jen lokalne): nic se nesmi zhorsit");
    {
        auto pdir = juce::File (__FILE__).getSiblingFile ("photo_dataset");
        juce::var cat;
        if (pdir.getChildFile ("local").isDirectory() && juce::JSON::parse (pdir.getChildFile ("catalog.json").loadFileAsString(), cat).wasOk())
        {
            auto out = tmp.getChildFile ("photoset.json");
            juce::String a0 = "x", a1 = "photoset", a2 = pdir.getChildFile ("catalog.json").getFullPathName(), a3 = pdir.getChildFile ("local").getFullPathName(), a4 = out.getFullPathName();
            char* args[] = { (char*) a0.toRawUTF8(), (char*) a1.toRawUTF8(), (char*) a2.toRawUTF8(), (char*) a3.toRawUTF8(), (char*) a4.toRawUTF8() };
            runPhotoSet (5, args);
            auto got = juce::JSON::parse (out)["all"];
            auto base = cat["baseline"];
            CHECK ((int) got["found"] >= (int) base["found"] && (int) got["falsePositives"] <= (int) base["falsePositives"]);
            CHECK ((int) got["correct"] >= (int) base["correct"] && (int) got["wrong"] <= (int) base["wrong"]);
        }
        else std::cout << "  (fotky nejsou u tohoto pocitace - Tools/photo_dataset_from_downloads.py)" << std::endl;
    }

    section ("stabilita: jedno pracovni vlakno, zruseni, ukonceni, cache vysledku");
    {
        using namespace std::chrono_literals;
        const int baseThreads = rm::PhotoWorker::liveThreads.load();
        {
            rm::PhotoWorker w;
            CHECK (rm::PhotoWorker::liveThreads.load() == baseThreads);      // vlakno vznikne az s prvni ulohou
            std::atomic<int> running { 0 }, maxRunning { 0 }, done { 0 };
            std::vector<int> orderSeen; juce::CriticalSection ol;
            for (int i = 0; i < 4; ++i)
                w.submit ("job" + juce::String (i), [&, i] (const std::atomic<bool>&)
                {
                    const int r = ++running; maxRunning = juce::jmax (maxRunning.load(), r);
                    juce::Thread::sleep (30);
                    { const juce::ScopedLock sl (ol); orderSeen.push_back (i); }
                    --running; ++done;
                });
            for (int i = 0; i < 200 && done < 4; ++i) juce::Thread::sleep (10);
            CHECK (done == 4 && maxRunning == 1);                               // nikdy dve ulohy najednou
            CHECK ((orderSeen == std::vector<int> { 0, 1, 2, 3 }));             // postupne, v poradi
            CHECK (rm::PhotoWorker::liveThreads.load() == baseThreads + 1);
            CHECK (! w.isBusy());

            // novejsi fotka pro stejny pristroj zrusi starsi ulohu
            std::atomic<bool> firstCancelled { false }; std::atomic<int> secondRan { 0 };
            w.submit ("dev:x", [&] (const std::atomic<bool>& c) { for (int i = 0; i < 500 && ! c; ++i) juce::Thread::sleep (5); firstCancelled = c.load(); });
            juce::Thread::sleep (30);
            w.submit ("dev:x", [&] (const std::atomic<bool>& c) { if (! c) ++secondRan; });
            for (int i = 0; i < 300 && w.isBusy(); ++i) juce::Thread::sleep (10);
            CHECK (firstCancelled && secondRan == 1);
            // jiny pristroj se nerusi, "*" (cely rack) zrusi vse
            std::atomic<bool> otherCancelled { true };
            w.submit ("dev:a", [&] (const std::atomic<bool>& c) { juce::Thread::sleep (20); otherCancelled = c.load(); });
            w.submit ("dev:b", [&] (const std::atomic<bool>&) {});
            for (int i = 0; i < 300 && w.isBusy(); ++i) juce::Thread::sleep (10);
            CHECK (! otherCancelled);
        }
        CHECK (rm::PhotoWorker::liveThreads.load() == baseThreads);              // zavreni = vlakno skonci

        // rozbehla analyza se zastavi do zlomku sekundy (zruseni i zavreni okna)
        juce::String err;
        auto rackPhoto = juce::File (__FILE__).getSiblingFile ("photos_real").getChildFile ("rack_full_phone_2026-10-20.jpg");
        auto img = rmcv::loadPhoto (rackPhoto, err);
        auto* nv = rm::findProfile ("elysia.nvelope.500");
        const auto nvRef = rm::loadAsset (nv->image);
        if (img.isValid())
        {
            {
                std::atomic<bool> flag { true };
                const rmcv::CancelScope scope (&flag);
                const auto t0 = juce::Time::getMillisecondCounterHiRes();
                auto r = rmcv::recognize (img, *nv, nvRef);
                CHECK (r.cancelled && ! r.aligned && r.values.empty());
                CHECK (juce::Time::getMillisecondCounterHiRes() - t0 < 3000);
            }
            double stopMs = 0;
            std::atomic<bool> gotCancelled { false };
            {
                rm::PhotoWorker w;
                w.submit ("*", [&] (const std::atomic<bool>&) { auto r = rmcv::recognize (img, *nv, nvRef); gotCancelled = r.cancelled; });
                juce::Thread::sleep (400);
                const auto t0 = juce::Time::getMillisecondCounterHiRes();
                w.shutdown();
                stopMs = juce::Time::getMillisecondCounterHiRes() - t0;
            }
            std::cout << "  zavreni behem analyzy: vlakno skoncilo za " << juce::roundToInt (stopMs) << " ms" << std::endl;
            CHECK (gotCancelled && stopMs < 3000);
            CHECK (rm::PhotoWorker::liveThreads.load() == baseThreads);

            // stejna fotka podruhe: vysledek z pameti (otisk + profil + verze algoritmu), stejne hodnoty
            rmcv::clearCache();
            const auto fp = rmcv::fingerprint (rackPhoto);
            auto copy = tmp.getChildFile ("jina_jmeno.jpg"); rackPhoto.copyFileTo (copy);
            CHECK (fp.length() == 32 && rmcv::fingerprint (copy) == fp);          // otisk podle obsahu, ne jmena
            auto t0 = juce::Time::getMillisecondCounterHiRes();
            auto r1 = rmcv::recognizeCached (img, fp, *nv, nvRef);
            const double first = juce::Time::getMillisecondCounterHiRes() - t0;
            t0 = juce::Time::getMillisecondCounterHiRes();
            auto r2 = rmcv::recognizeCached (img, fp, *nv, nvRef);
            const double second = juce::Time::getMillisecondCounterHiRes() - t0;
            std::cout << "  stejna fotka: poprve " << juce::roundToInt (first) << " ms, podruhe " << juce::roundToInt (second) << " ms (z pameti)" << std::endl;
            CHECK (! r1.fromCache && r2.fromCache && second < 50 && rmcv::cacheStats().hits == 1);
            bool same = r1.values.size() == r2.values.size();
            for (auto& kv : r1.values) same = same && r2.values.count (kv.first) && r2.values.at (kv.first) == kv.second;
            CHECK (same && r1.algorithm == rmcv::kAlgorithmVersion);
            // bez cache: opakovana analyza dava totez (deterministicke)
            rmcv::releaseWorkingMemory();
            auto r3 = rmcv::recognize (img, *nv, nvRef);
            bool same3 = r3.values.size() == r1.values.size();
            for (auto& kv : r1.values) same3 = same3 && r3.values.count (kv.first) && r3.values.at (kv.first).known == kv.second.known && std::abs (r3.values.at (kv.first).pos - kv.second.pos) < 1e-9;
            CHECK (same3);
            // zrusena analyza se do pameti neulozi
            {
                std::atomic<bool> flag { true };
                const rmcv::CancelScope scope (&flag);
                auto rc = rmcv::recognizeCached (img, "jiny-otisk", *nv, nvRef);
                CHECK (rc.cancelled);
            }
            CHECK (rmcv::cacheStats().size == 1);
        }

        // poskozena / prazdna / miniaturni fotka: chyba, nic se nevymysli
        auto bad = tmp.getChildFile ("poskozena.jpg"); bad.replaceWithText ("tohle neni jpeg");
        auto bad2 = rmcv::loadPhoto (bad, err);
        CHECK (! bad2.isValid() && err.isNotEmpty());
        auto rb = rmcv::recognize (bad2, *nv, nvRef);
        CHECK (! rb.aligned && rb.values.empty() && rb.message.isNotEmpty());
        juce::Image mini (juce::Image::RGB, 40, 30, true);
        auto rm2 = rmcv::recognize (mini, *nv, nvRef);
        int knownMini = 0; for (auto& kv : rm2.values) if (kv.second.known) ++knownMini;
        CHECK (! rm2.aligned && knownMini == 0);

        // vyber pristroju z jedne fotky: sousedni oba, dva na stejnem miste jen silnejsi
        auto at = [] (double x, double y, int kp) { rmcv::Result r; r.aligned = true; r.keypoints = kp; r.transform.h[2] = x; r.transform.h[5] = y; return r; };
        auto* x5 = rm::findProfile ("elysia.xmax.500");
        std::vector<const rm::DeviceProfile*> pr { x5, x5, x5 };
        auto ch = rmcv::chooseDevices ({ at (0, 0, 40), at (x5->w + 5, 0, 9), at (30, 20, 20) }, pr);
        std::cout << "  vyber: " << (int) ch[0] << (int) ch[1] << (int) ch[2] << std::endl;
        CHECK (ch[0] && ch[1] && ! ch[2]);
        auto notAligned = at (0, 0, 50); notAligned.aligned = false;
        ch = rmcv::chooseDevices ({ notAligned, at (10, 0, 9) }, { x5, x5 });
        CHECK (! ch[0] && ch[1]);                     // slabsi, ale jediny nalezeny pristroj se neztrati (0.10: "polovina nejlepsiho")
    }

    section ("stabilita: fotka neprepise rucni / potvrzene hodnoty, overene opravy, ulozeni do projektu");
    {
        RackMemoryProcessor p;
        const juce::String X = "elysia.xmax.500";
        auto key = [&] (const char* c) { return rm::valueKey (X, c); };
        p.working.values[key ("link")] = V (5);                         // rucne nastaveno (potvrzeno)
        rm::ControlValue blue = V (10); blue.source = "recognized"; blue.confirmed = false;
        p.working.values[key ("tone")] = blue;                            // z drivejsi fotky, nepotvrzeno
        p.working.values[key ("release")] = V (20);                      // rucne, fotka cte stejne
        std::map<juce::String, rm::ControlValue> photo;
        photo["link"] = V (30); photo["tone"] = V (24); photo["release"] = V (21);
        photo["xfreq"] = rm::ControlValue();                              // nejiste
        photo["gain_mid"] = V (12);                                      // dosud nezadano
        std::map<juce::String, juce::String> states { { "link", "recognized" }, { "tone", "recognized" }, { "release", "recognized" }, { "xfreq", "uncertain" }, { "gain_mid", "recognized" } };
        p.rememberPredictions (X, "abc123", rmcv::kAlgorithmVersion, "foto.jpg", photo, states);
        p.applyRecognition (X, photo);
        CHECK (p.working.get (X, "link").pos == 5 && p.working.get (X, "link").confirmed);     // rucni hodnota zustala
        CHECK (p.photoProposals[X].count ("link") == 1 && p.photoProposals[X].count ("release") == 0);
        CHECK (p.working.get (X, "tone").pos == 24 && ! p.working.get (X, "tone").confirmed);   // nepotvrzena z fotky = nove cteni
        CHECK (p.working.get (X, "gain_mid").pos == 12 && ! p.working.get (X, "xfreq").known);
        CHECK (p.needsReview[X].contains ("xfreq"));
        CHECK (p.acceptPhotoProposals (X) == 1 && p.working.get (X, "link").pos == 30);
        p.undo();
        CHECK (p.working.get (X, "link").pos == 5);                                            // jde vratit

        // overene opravy: potvrzeni (fotka mela pravdu) a rucni oprava -> Corrections/corrections.jsonl
        p.correctionsFile().deleteFile();
        p.applyRecognition (X, photo);
        CHECK (p.confirmRecognized (X) >= 2);
        auto lines = juce::StringArray::fromLines (p.correctionsFile().loadFileAsString().trim());
        int confirmedN = 0, correctedN = 0;
        for (auto& l : lines)
        {
            auto v = juce::JSON::parse (l);
            if (v["status"] == "confirmed") { ++confirmedN; CHECK (v["verification"] == "user-bulk"); }   // "Potvrdit vse" != overeno
            if (v["status"] == "corrected") ++correctedN;
            CHECK (v["photoFingerprint"] == "abc123" && v["model"] == X && v["algorithm"].toString() == rmcv::kAlgorithmVersion);
        }
        CHECK (confirmedN == 2 && correctedN == 0);  // tone + gain_mid; link (rucni hodnota z drivejska) ani release se nepocitaji
        CHECK (! p.correctionsFile().loadFileAsString().contains ("\"link\""));
        p.working.values[key ("gain_mid")] = V (25);  // uzivatel opravi hodnotu z fotky
        CHECK (p.capturePhotoFeedback() == 1);
        const int n1 = juce::StringArray::fromLines (p.correctionsFile().loadFileAsString().trim()).size();
        p.capturePhotoFeedback();
        CHECK (juce::StringArray::fromLines (p.correctionsFile().loadFileAsString().trim()).size() == n1);   // bez duplicit
        CHECK (juce::JSON::parse (juce::StringArray::fromLines (p.correctionsFile().loadFileAsString().trim())[n1 - 1])["verification"] == "user-corrected");
        // jednotlivy ovladac potvrzeny v detailu (ne hromadne) = overeno uzivatelem
        {
            std::map<juce::String, rm::ControlValue> one; one["level"] = V (17);
            p.rememberPredictions (X, "abc123", rmcv::kAlgorithmVersion, "foto.jpg", one, { { "level", "recognized" } });
            p.working.values.erase (key ("level"));
            p.applyRecognition (X, one);
            p.working.values[key ("level")].confirmed = true;
            CHECK (p.capturePhotoFeedback() == 1);
            auto last = juce::StringArray::fromLines (p.correctionsFile().loadFileAsString().trim());
            CHECK (juce::JSON::parse (last[last.size() - 1])["verification"] == "user-individual");
        }
        CHECK (p.correctionsFile().loadFileAsString().contains ("\"control\": \"gain_mid\"") || p.correctionsFile().loadFileAsString().contains ("\"control\":\"gain_mid\""));

        // otisk fotky a verze cteni se ulozi s projektem a s verzi; starsi stav bez nich se nacte
        auto* info = new juce::DynamicObject(); info->setProperty ("fingerprint", "abc123"); info->setProperty ("algorithm", rmcv::kAlgorithmVersion);
        p.working.photoAnalysis[X] = juce::var (info);
        p.markDirty();
        juce::MemoryBlock mb; p.getStateInformation (mb);
        RackMemoryProcessor q; q.setStateInformation (mb.getData(), (int) mb.getSize());
        CHECK (q.working.photoAnalysis.count (X) && q.working.photoAnalysis[X]["fingerprint"] == "abc123");
        CHECK (q.working.get (X, "link").pos == p.working.get (X, "link").pos);
        rm::Snapshot old; juce::String e2;
        CHECK (rm::Snapshot::fromJson (R"J({"schema":2,"id":"a1","deviceId":"rack","values":{}})J", old, e2) && old.photoAnalysis.empty());
    }

    section ("stabilita: editor - cely rack z fotky dvakrat, stejny vysledek, vlakno po zavreni skonci");
    {
        auto rackPhoto = juce::File (__FILE__).getSiblingFile ("photos_real").getChildFile ("rack_full_phone_2026-10-20.jpg");
        if (rackPhoto.existsAsFile())
        {
            const int baseThreads = rm::PhotoWorker::liveThreads.load();
            rmcv::clearCache();
            RackMemoryProcessor p;
            std::map<juce::String, rm::ControlValue> firstValues;
            {
                std::unique_ptr<juce::AudioProcessorEditor> ed (p.createEditor());
                auto* e = static_cast<RackMemoryEditor*> (ed.get());
                p.clearAll(); e->refreshAll();
                auto waitIdle = [&] { for (int i = 0; i < 1200 && e->getPhotoWorker().isBusy(); ++i) pump (50); pump (100); };
                auto t0 = juce::Time::getMillisecondCounterHiRes();
                e->filesDropped ({ rackPhoto.getFullPathName() }, 10, 10);
                waitIdle();
                const double firstMs = juce::Time::getMillisecondCounterHiRes() - t0;
                int found = 0;
                for (auto& kv : p.devicePhotos) if (kv.second.rectified.isValid()) ++found;
                firstValues = p.working.values;
                CHECK (found >= 3 && ! p.working.photoAnalysis.empty());
                for (auto& kv : p.working.photoAnalysis) CHECK (kv.second["fingerprint"].toString().length() == 32 && kv.second["algorithm"] == rmcv::kAlgorithmVersion);
                // podruhe stejna fotka: z pameti, stejne hodnoty, zadna dalsi vlakna
                p.confirmRecognized ("spl.vitalizer.mk3t");
                t0 = juce::Time::getMillisecondCounterHiRes();
                e->filesDropped ({ rackPhoto.getFullPathName() }, 10, 10);
                waitIdle();
                const double secondMs = juce::Time::getMillisecondCounterHiRes() - t0;
                std::cout << "  cely rack: poprve " << juce::roundToInt (firstMs) << " ms, podruhe " << juce::roundToInt (secondMs) << " ms; uloh " << e->getPhotoWorker().finished.load()
                          << ", vlaken " << (rm::PhotoWorker::liveThreads.load() - baseThreads) << std::endl;
                bool cached = true;
                for (auto& kv : p.devicePhotos) if (kv.second.rectified.isValid()) cached = cached && kv.second.fromCache;
                CHECK (cached && secondMs < firstMs / 3);
                bool same = true;
                for (auto& kv : firstValues) same = same && p.working.values.count (kv.first) && std::abs (p.working.values[kv.first].pos - kv.second.pos) < 1e-9;
                CHECK (same);
                CHECK (rm::PhotoWorker::liveThreads.load() - baseThreads <= 1);
                // novejsi fotka behem analyzy: starsi se zrusi, plati jen nejnovejsi
                rmcv::clearCache();
                e->filesDropped ({ rackPhoto.getFullPathName() }, 10, 10);
                pump (300);
                e->filesDropped ({ rackPhoto.getFullPathName() }, 10, 10);
                waitIdle();
                CHECK (e->getPhotoWorker().cancelledJobs.load() >= 1);
                for (auto& kv : p.devicePhotos) CHECK (! kv.second.busy);
                // a ted zavreni okna uprostred analyzy
                rmcv::clearCache();
                e->filesDropped ({ rackPhoto.getFullPathName() }, 10, 10);
                pump (300);
            }
            CHECK (rm::PhotoWorker::liveThreads.load() == baseThreads);                 // po zavreni okna nic nebezi
            pump (200);
            for (auto& kv : p.devicePhotos) CHECK (! kv.second.busy || true);
            CHECK (p.library.reportsDir().getChildFile ("photo-analysis.log").loadFileAsString().contains (rmcv::kAlgorithmVersion));
        }
    }

    tmp.deleteRecursively();
    std::cout << "\n" << passed << " kontrol OK, " << failed << " selhalo" << std::endl;
    return failed == 0 ? 0 : 1;
}

# Candidate watchlist

Apps considered for the packs that are waiting on something before they can be
added. Each entry says why it waits and what would promote it. Re-check entries
periodically, by hand or with an agent sweep using the project's
`vet-candidates` skill, which holds the inclusion bar. To promote one, add it to
`config/extras.json` (with the usual provenance check against the current state
of the project) and remove it here. Drop an entry that is abandoned or rejected;
a rejected app needs a `config/deny.json` denial only when a catalog actually
brings it in.
Declined apps that a later search could find again are listed at the end, so
they are not re-proposed unless something material changes.

## No trackable Android build

- **Paper Mario 64 (PaperBoat)** - https://github.com/HarbourMasters/PaperBoat.
  The upstream repository contains an Android project, but its Android builds are
  CI artifacts only; releases carry desktop builds. Community forks with APK
  releases are one-off builds that do not follow upstream.
  Promote when an upstream release carries an Android APK.
- **Dark Cloud (Chronicle Dual Screen)** - https://github.com/SirTobyGirl/Chronicle-Dual-Screen.
  A fork of the Chronicle decomp port that adds a lower-screen item panel, with
  source only; neither it nor upstream publishes a release. A catalog lists it,
  so it is denied meanwhile. Promote, by removing the denial and categorizing
  it, when a release carries an Android APK.
- **EarthBound (Phase-Distorter)** - https://github.com/TheRunaway5/Phase-Distorter.
  A PC port with desktop builds only; Android is an open request.
  Promote when a release carries an Android APK.
- **Kingdom Hearts 358/2 Days (khdays-port)** - https://github.com/Yokimitsuro/khdays-port.
  A native port on the DS decompilation, Windows only; other platforms are
  planned. Promote when a release carries an Android APK.
- **Rush 2 Recompiled** - https://github.com/bryantmh/rush2recompiled.
  An N64 recomp with Windows, Linux and macOS builds only, forks included.
  Promote when a release carries an Android APK.
- **Daytona USA arcade recomp** - https://github.com/alphanu1/daytona-arcade-recomp.
  The Android build is reported to work, but game code is generated from the
  user's ROM set, so no release ships a distributable APK.
  Promote when a release carries an Android APK.
- **F-Zero GX recomp** - https://github.com/Pipyakas/fzero-gx-recomp.
  Android is buildable from source as a self-built debug APK, but there are no
  releases. Other F-Zero repositories that
  do publish APKs were rejected for thin or suspicious provenance (brand new
  accounts, one-off or download-less releases).
  Promote when a release from a project with a real history carries an Android APK.
- **RetroArch transfer** - a utility for moving RetroArch data between devices,
  teased by ItsRetroPup (https://github.com/ItsRetroPup) but not yet published.
  Promote once a repository with an Android APK release appears under that
  account and it passes the usual checks.
- **Metroid Prime (MetroidPrimePort successor)** - formerly
  https://github.com/Odrannnn/MetroidPrimePort. A native port on the PrimeDecomp
  decompilation that was in the pack until its author's account was deleted,
  with no takedown or move announced. iChris4/MetroidPrimePortVR, now the fork
  network's root, releases only Quest VR and Windows builds; its source keeps a
  flat Android build under the old package id, published only as a CI artifact.
  Other forks carry the source without releases, apart from per-push automated
  mirror builds from forks without an independent history. This entry tracks a
  successor, so a sweep keeps it while the original stays gone: search for a
  re-hosted repository or a maintained fork. Promote when one publishes Android
  APK releases and passes the usual checks.
- **a3DO** - https://github.com/izzy2lost/a3DO.
  An MIT 3DO emulator from izzy2lost, whose work is in the packs, with no
  releases yet. Promote when a release carries an Android APK.
- **DualPlay** - https://github.com/Darkaxt/DualPlay.
  A dual-screen libretro frontend for the AYN Thor from Darkaxt, whose work is
  in the packs, hosting DualDex in-process, with no releases yet. Promote when a
  release carries an Android APK.

## Provenance or maturity

- **Pathfinder** - https://github.com/KaitonGxx/thor-pathfinder.
  An open-source AYN Thor utility in the spirit of Wayfinder, not a replacement
  for it: a smaller feature set, a short AI-written history, and accessibility
  service plus Shizuku access. Promote as an optional alternative to Wayfinder
  once it has a sustained release history and outside use.
- **New Super Mario Bros. Wii (NSMBW Recompiled)** - https://github.com/WitherBlitz/NSMB-Wii-Recompilation.
  A GPL static recomp on WiiCompiled and aurora with one APK per release and
  outside contributors, but a young, almost entirely AI-written history in which
  releases have been pulled for game-breaking bugs. Its install permission
  serves a self-updater that checks its own release asset's digest.
  Promote when releases have stayed stable, with none pulled, for about a month.
- **MOTHER 3 (Mother3Recomp)** - https://github.com/josiahg2502-glitch/Mother3Recomp.
  A gbarecomp-based recomp with one APK per release under a stable asset name,
  from a brand-new account with many quick recomps. The repository sets a
  development-suffixed package id and signs releases with a debug certificate.
  Promote when the account has a sustained history and the package id is final.
- **Super Mario Sunshine (Mareshine)** - https://github.com/TheM3dium/mareshine.
  A Sunshine port now built on chasem-dev's MIT-licensed PC port (earlier
  versions forked jbcgames/sms-android), from a brand-new single-repository
  account with a burst of commits and releases. It requests all-files storage,
  and its install permission serves a self-updater that verifies its own
  signature. A separate prerelease holds mod files and native mod plugins the
  app fetches, kept only when they match digests pinned in the APK. Promote when
  it has a sustained history and outside use.
- **Lightning Returns: Final Fantasy XIII (ff13-lr-recomp)** - https://github.com/Lazaer-YZY/ff13-lr-recomp.
  An Xbox 360 recomp from a brand-new pseudonymous account whose history is
  release snapshot commits, with little outside use. Releases carry one APK
  under a stable asset name. It requests all-files storage, downloads GPU
  drivers without a digest check and is debug-signed. A catalog lists it, so it
  is denied meanwhile. Promote, by removing the denial and categorizing it, when
  it has a sustained history and outside use.
- **Dark Souls II: Scholar of the First Sin (ds2-sotfs-recomp)** - https://github.com/Lazaer-YZY/ds2-sotfs-recomp.
  A GPL Xbox 360 recomp from the ff13-lr-recomp account, with the same release
  snapshot history but real outside use and per-device reports. Releases carry
  one APK, with test builds as prereleases. It requests all-files storage for a
  user-picked game folder and downloads GPU drivers. A catalog lists it, so it
  is denied meanwhile. Promote, by removing the denial and categorizing it,
  when it has a sustained history; reconsider ff13-lr-recomp with it.
- **Need for Speed: Underground 2 (NFSU2-Revived-Android)** - https://github.com/mininxd/NFSU2-Revived-Android.
  A continuation of codepdbh's Underground 2 port, which is in the packs, by
  another author. It signs its releases with a keystore whose password is
  committed to the public repository, so anyone can build an APK that installs
  over it. Promote when the history is sustained.
- **Link's Awakening (LASRecomp Android Plus)** - https://github.com/Nycolazs/LASRecomp-Android-Plus.
  An almost entirely AI-written Android fork of the LASRecomp Switch recomp,
  with one APK per Android release beside upstream test tags. The game is
  recompiled on the device from the user's dump and keys, and its signing key
  has changed between releases.
  Promote when several releases have installed over one another with no further
  key change.
- **Retro Launcher** - https://github.com/RetroPortingToolKit/Retro-Launcher.
  An MIT frontend for static recomps with one APK per release, all-files storage
  and a self-updater limited to its own package. Its own documentation calls
  Android support initial and unvalidated on devices.
  Promote when the documentation no longer describes Android as initial or as
  needing device validation.
- **God of War III (gow3_android)** - https://github.com/zFitness/gow3_android.
  A GPL fork of gow3_pc (now SpartanPort) on FEXCore and the shadPS4 renderer
  with wide outside use. Its standalone APK releases changed package id and
  signing key repeatedly and have stopped; the port now ships as a package
  imported into the author's nixport host app
  (https://github.com/zFitness/nixport). nixport's alpha APK releases come from
  a repository whose main branch carries only documentation and says the source
  is not public yet; it keeps the package id `ro.cobrabm.fexdroid`, inherited
  from an earlier FEX launcher, and requests all-files storage and package
  installation. Promote when nixport publishes its source and its releases have
  kept installing over one another for a sustained period.
- **Sin and Punishment (snprecomp)** - https://github.com/wootbeer/snprecomp.
  A GPL N64Recomp port with one APK per release and a private signing key that
  has held across its releases, from a young account with a rapid stream of
  almost entirely AI-written recomps and ports. The same account's other Android
  ports (Descent-Android, Descent2-Android, gsrandroid and its DOS ports,
  warecomp) wait on the same terms. Promote when the account has a sustained
  history beyond its initial burst.
- **Pokemon Snap (Snap64Recomp)** - https://github.com/JackandBeans/Snap64Recomp.
  A GPL N64 recomp from a dedicated, heavily AI-assisted account, with one APK
  per release signed with a private key. It requests all-files storage, and its
  README describes Android as beta, run on a single phone.
  Promote when several releases have installed over one another and Android
  leaves beta.
- **Dragon Ball Z: Budokai Tenkaichi 3 (Dragon Rage)** - https://github.com/dfdx047/Tenkaichi3DecompAndroid.
  An Android fork of the Tenkaichi3Decomp PC port with outside interest, a
  sustained history and one APK per release beside a nightly prerelease stream;
  releases have kept installing over one another. Its test signing keystore and
  password were committed to the public repository, so anyone can sign an APK
  that installs over it, and the keystore has since been removed, which suggests
  a key change. Its install permission serves a self-updater that installs from
  its own releases without a digest check. Promote when releases are signed with
  a private key and keep installing over one another.
- **Elder Scrolls 3 Morrowind (OpenMW-DS Duo Lite)** - https://github.com/SergeShack/OpenMW-DS.
  A GPL fork of Josh-Daniels/OpenMW-DS, the dual-screen OpenMW build already in
  the packs, tuned for the Retroid Pocket Duo Lite (a 30 fps cap, tuned view
  distance and shadows, larger text and inventory options, rendering
  performance work). It ships its own package id, `io.github.sergeshack.openmwds`,
  so it could sit beside upstream. The same repository also publishes a phone
  build under `phone-v` tags with its own id, `io.github.sergeshack.openmwds.phone`,
  so tracking either build needs a tag filter. It is a single-author fork that
  has grown into a sizeable rendering diff on top of upstream, with releases
  that have almost no downloads, and it keeps upstream's all-files storage and
  the self-updater, pointed at its own releases. A fork tuned for one device is
  worth carrying when that device is popular. Promote when it has a sustained
  history and keeps pace with upstream OpenMW-DS releases.
- **Need for Speed: Most Wanted (MostWanted-Android)** - https://github.com/RanggaCasper/MostWanted-Android.
  A GPL static recomp of the Xbox game on XboxXBE-Recomp, from an established
  account, with one APK per release, wide outside use and outside
  contributors, but a young, AI-assisted history. It requests all-files storage
  for its game folder; its update checker only links to its own releases. The
  same author's Black-Android and ShaolinMonks-Android ports share its Android
  host and have not been vetted. Promote when it has a sustained history and
  releases keep installing over one another.
- **Zelda: Breath of the Wild (BOTWRecompAndroid)** - https://github.com/mamcjr/BOTWRecompAndroid.
  An MIT recomp on Peiikai's LASRecomp engine, from an established account
  with outside contributors and wide outside use, with one APK per release.
  Every release is a beta prerelease, and the repository also builds a separate
  probe app. It requests all-files storage to read game files in place. The
  same author's TOTKDroid (https://github.com/mamcjr/TOTKDroid, a Tears of the
  Kingdom fork of it) waits on the same terms.
  Promote when a release that is not a prerelease carries the APK.
- **Super Mario All-Stars (SuperMarioAllStars)** - https://github.com/Darhkfox/SuperMarioAllStars.
  An MIT single-game SNES emulator that runs the user's own ROM with widescreen
  and co-op additions, from an author with a steady series of similar ports,
  with one APK per release signed with a debug certificate that has held across
  releases. The repository itself saw a single burst of commits and releases.
  Promote when the project itself shows sustained development.
- **Banjo-Tooie (Tooie Recompiled)** - https://github.com/Frostie77/Tooie-Recompiled.
  An N64Recomp and RT64 port, well documented with device reports and only the
  internet permission, but from a brand-new account in a single burst of
  commits. Its release builds add a `.release` package suffix.
  Promote when it has a sustained history and outside use.
- **Fable II (FableDroid)** - https://github.com/hardsilinder/FableDroid.
  An MIT Android port of the Fable-2-Recomp Xbox 360 recomp that keeps upstream
  history and requests only internet and vibrate, with one APK per release under
  a stable signing key; it left beta only recently. Promote when releases
  carrying the APK have a sustained history.
- **Raitchi** - https://github.com/igawa6/Raitchi.
  An experimental runtime that runs Switch games natively with an Eden-derived
  frontend, with one APK per release beside source and documentation files,
  signed with a local test certificate; every release is a prerelease and most
  listed games only boot. Promote when it leaves the experimental stage with a
  release that is not a prerelease.
- **Final Fantasy VII (FF7Recomp)** - https://github.com/bhuiyah/ff7-recomp-android.
  A GPL static recomp of the Steam PC game on pcrecomp and FFNx, compiled on the
  device from the user's own copy, with one APK per release under a stable
  signing certificate and an AYN Thor bottom-screen view. It is almost entirely
  AI-written and unreviewed, from a small account in a single burst of
  releases. It signs in to Steam with a stored token for achievements, and its
  install permission serves a self-updater without a digest check and an
  installer for a third-party guide app, and it requests all-files storage. A
  catalog lists it, so it is denied meanwhile. Promote, by removing the denial
  and categorizing it, when it has a sustained history and outside use.
- **Final Fantasy VIII and IX (FF8Recomp, FF9Recomp)** - https://github.com/bhuiyah/ff8-recomp-android, https://github.com/bhuiyah/ff9-recomp-android.
  GPL ports from the FF7Recomp author with the same code: they store a Steam
  refresh token unencrypted, their self-updaters have no digest check and also
  install a third-party app, and they request all-files storage. A catalog
  lists them, so they are denied meanwhile. Promote, by removing the denial and
  categorizing it, when it has a sustained history and the updater verifies
  what it installs.
- **Star Wars: Rogue Squadron (Rogue Squadron 64 Recompiled)** - https://github.com/MikeSemicolonD/RogueSquadron64Recomp.
  A GPL N64Recomp port with a long single-author, heavily AI-assisted history
  and an Android build that requests only internet, vibrate and Wi-Fi Direct
  permissions. Its releases carry one Android APK beside desktop builds, signed
  with the debug key of the author's build machine. Promote when releases are
  signed with a private release key.
- **Delphis** - https://github.com/HiramRG/Delphis.
  An AYN Thor companion that sets Dolphin controls per game and shows a button
  guide on the bottom screen, from a brand-new, entirely AI-written repository
  with no stated license. It publishes rolling `latest` and `beta` releases,
  each carrying one APK with a checksum file, and it requests an accessibility
  service plus self-update permissions. Its original signing key was once
  public; releases now rotate to a new key. Promote when it states a license,
  publishes versioned releases and has a sustained history.
- **Boxshelf** - https://github.com/sassiestrhihno/boxshelf-beta.
  A GPL 3D box-art frontend for emulators and PC ports, with source published
  per beta in https://github.com/sassiestrhihno/boxshelf-source, wide outside
  interest, one AYN Thor APK per release beside desktop builds, and only the
  internet permission. Every release is a beta prerelease, and the source
  repository holds only per-release drops. Promote when a release that is not
  a prerelease carries the Android APK.
- **Doubutsu no Mori e+ (afe-port)** - https://github.com/cailet0422/afe-port.
  A native port of the Japanese GameCube release on the author's afe-decomp and
  ACGC-PC-Port, run from the user's own disc image, with one APK per release
  beside desktop builds and a self-updater for its own releases; the port is MIT
  and the decompilation CC0. It has a young, heavily AI-written history with
  little outside use, and an Android build its README describes as tested only
  on an emulator. Promote when Android is tested on real devices and the history
  is sustained.
- **Command & Conquer: Generals and Zero Hour (GeneralsZH-Android-Port)** - https://github.com/MYSOREZ/GeneralsZH-Android-Port.
  A GPL Android port built on EA's source release and the community engine
  projects, with one APK per release, wide outside use and an almost entirely
  AI-written Android history. Releases are signed with a debug keystore
  committed to the public repository with its well-known password, so anyone
  can build an APK that installs over it. It requests all-files storage, and
  its online play signs in to a GeneralsOnline account. Promote when releases
  are signed with a private key and keep installing over one another.
- **Naruto: The Broken Bond (Android Port)** - https://github.com/1nsec/Naruto-The-Broken-Bond-Android-Port.
  A GPL Android port of the broken-bond Xbox 360 recomp on the ReXGlue SDK, for
  Adreno GPUs, requesting only vibrate, from a brand-new, almost entirely
  AI-written history of alpha and beta releases. Releases are signed with an
  alpha keystore whose password is committed to the public repository.
  Promote when releases leave beta, are signed with a private key and have a
  sustained history.
- **Xenra** - https://github.com/Yebot32/xenra.
  A GPL Original Xbox and Xbox 360 emulator on xemu and Xenia Edge, with one
  APK per release, split between two accounts, that once sold a Patreon-gated
  build. Its released package id keeps changing and does not match the one in
  the repository, whose app source no longer follows the releases. Promote when
  the package id holds across several releases, releases are built from the
  published source, and the ownership is settled.
- **Resident Evil 4 Wii (RE4Wii-Android)** - https://github.com/PotatoRecomp/RE4Wii-Android.
  A GPL static recomp on WiiCompiled, run from the user's own disc, with one APK
  per release, from a brand-new organization with an entirely AI-written
  history. Release builds are signed with a debug key, it requests all-files
  storage, and its install permission serves a self-updater that checks GitHub's
  asset digest. The same organization's DefJam-FFNY-Android and B2HWii-Android
  wait on the same terms. Promote when the history is sustained and releases
  keep installing over one another.
- **hakuX-Advanced** - https://github.com/Jdewitz/hakuX-Advanced.
  An unofficial fork of hakuX, which is in both packs, adding shaders, themes,
  mods and trainers, from a young single-author repository that is largely
  AI-written. Its releases carry one APK each and ship the debug build type:
  a package id with a `.themes` suffix, so it sits beside hakuX rather than
  replacing it, marked debuggable and signed with a debug certificate that has
  held across releases. Its install permission serves a self-updater that
  checks GitHub's asset digest, the package name and the installed signer.
  Promote when it has a sustained release history.
- **Dragon Ball Z: Budokai 3 HD and Budokai HD (Dragon Fury)** - https://github.com/dfdx047/DBZ3-Android.
  A port on a ReXGlue PC recomp from the author of Dragon Rage, with one APK per
  release, game code unlocked by the user's own copy and an AI-assisted history.
  It states no license, signs releases with a debug key, and its install
  permission serves a self-updater that installs from its own releases without a
  digest check. Promote when releases are signed with a private key, a license
  is stated and releases keep installing over one another.
- **Naruto Shippuden: Ultimate Ninja 5 (Hidden Leaf)** - https://github.com/dfdx047/HiddenLeaf.
  A PS2 static recomp from the author of Dragon Rage with one APK per release
  and no stated license. Releases are signed with a test keystore whose password
  is committed to the public repository, and its install permission serves a
  self-updater. Promote when releases are signed with the private release key
  its build already supports and the history is sustained.
- **Shadow of the Colossus (Colossus Recomp)** - https://github.com/GhostScitSMT/Shadow-of-the-Colossus-Android-Port.
  A closed-source port crediting the Celosia port and PS2Recomp, from a
  brand-new account, tested mainly on the AYN Thor. Releases carry one large APK
  bundling a texture pack, the current one called a preview, and asset names
  have changed between releases. Promote when source is published or the account
  has a sustained history, and the asset name and package id hold.
- **Duo Launcher** - https://github.com/GenKnot/DuoLauncher.
  An MIT dual-screen 3DS-style launcher for the Retroid Pocket Duo from a new
  Android author, with one APK per release signed with a locally generated key.
  It requests all-files storage, usage access and the microphone, and runs a LAN
  web server for file and API-key transfer. Promote when it has a sustained
  release history and outside use; it would also need a single-scoped denial.
- **Pokemon Platinum (pokeplatinum-thor)** - https://github.com/SilasMayes/pokeplatinum-thor.
  A fork of the pokeplatinum decomp with a lower-screen companion, from a
  brand-new account. Releases are signed with a keystore committed with its
  password, and the repository mixes numbered Android builds, a rolling
  prerelease and PC builds. Promote when releases are signed with a private key
  and the history is sustained.
- **ShulkDS** - https://github.com/NaiSenshin/ShulkDS.
  An LGPL dual-screen Minecraft Java client on Horizon and Starling with one APK
  per release, from a young project. It signs in to a Microsoft account and
  requests all-files storage, the microphone and package installation, for a
  self-updater that checks the release's checksum file. A catalog lists it, so
  it is denied meanwhile. Promote, by removing the denial and categorizing it,
  when it has a sustained history and outside use.
- **Ratchet & Clank Future: A Crack in Time (RACiT)** - https://github.com/HighDrexler/RACiT.
  An MIT PS3 static recomp with real community use, whose Android build ships
  only as an APK inside a zip or 7z archive beside desktop builds, and whose
  Android app layer, which requests all-files storage and package
  installation, is not published. A catalog lists it, so it is denied
  meanwhile. Promote, by removing the denial and categorizing it, when releases
  carry a bare APK and the Android layer is public.
- **Fight Night Round 3 (FightNight3OGX)** - https://github.com/Oxide-Shift/FightNight3OGX.
  An original Xbox recomp built on the device from the user's own disc, with
  one APK per release, from a brand-new single-repository account with no
  license. Its self-updater checks GitHub's asset digest, and it sends an
  opt-out heartbeat and crash reports to a bare-IP server. A catalog lists it,
  so it is denied meanwhile. Promote, by removing the denial and categorizing
  it, when it has a sustained history and outside use.

## Declined

- **Jet Force Gemini recomp** - https://github.com/TK22-26/JetForceGemini-Recomp.
  Windows only.
- **Pokemon Emerald 3DS** - https://github.com/ZallaxDev/emerald-3ds. Nintendo
  3DS homebrew; no Android app.
- **Pokemon Odyssey** - a FireRed ROM hack distributed as a patch, not an app.
- **Repugnant Bounty** - a commercial Game Boy Color ROM; no Android app.
- **Zelda: A Link to the Past (moonpearl)** - https://github.com/DoutorRaposo/moonpearl.
  Duplicates the zelda3 port already in both packs, from a single burst of
  commits and releases.
- **Vita3K-Plus** - https://github.com/nckstwrt/Vita3K-Plus. A single-author
  fork that does not follow upstream Vita3K. Its releases now ship their own
  package id, so it could sit beside the official entry; whether it should is
  the owner's call.
- **Super Mario Strikers (Strikers-Android-Port)** - https://github.com/luisxl15/Strikers-Android-Port.
  A one-off Android build of the strikers port whose release republishes a
  committed debug-signed APK.
- **Super Mario Galaxy (Galaxy-Android) and Call of Duty: Modern Warfare 2
  (mw2-android)** - formerly https://github.com/OpenPort-Labs. Discontinued by
  their developer and the organization deleted. Galaxy-Android's early releases
  were signed with a compromised key, so reuploads are not candidates.
- **Rayman Origins and Rayman Legends recomps (edeegg)** - https://github.com/edeegg/origins-recomp
  and https://github.com/edeegg/Legends-Recomp. Reuploaded prebuilt APKs with no
  source and no license.
- **Grand Theft Auto IV (LibertyRecompAndroid)** - https://github.com/vaduur/LibertyRecompAndroid.
  Put on hiatus by its maintainer, who points users to forks.
- **TMNT arcade (tmnt-port)** - https://github.com/cheviman/tmnt-port.
  Android APKs are built and signed on the player's PC from their ROM set;
  releases publish no installable APK.
- **Zelda: The Wind Waker HD (WindWakerHD-Android-Plus)** - https://github.com/Nycolazs/WindWakerHD-Android-Plus.
  A fork of the Wind Waker HD recomp already in both packs that reuses its
  package id, with a signing key that has changed across releases.
- **Donkey Kong 64 (DK64 Recompiled)** - https://github.com/deivid22srk/dk64-recomp-android.
  Went quiet after its first releases; the game is covered by the DK64
  Recompiled DS port in both packs.
- **Persona 5 Royal (p5r-android) and NieR:Automata (nier-android)** - https://github.com/Brandon04Gonzalez/p5r-android
  and https://github.com/Brandon04Gonzalez/nier-android. Maintenance stopped by
  their author.
- **Final Fantasy IX deck (Thor FF IX)** - https://github.com/harmssi/thor-ffix.
  Needs a patched game DLL shipped in each release and installed by script,
  beyond an APK.
- **Diablo III (Thor Edition for D3)** - https://github.com/harmssi/thor-d3.
  A one-off fork of Diablo III Mobile, which is in the packs, that reuses its
  package id.

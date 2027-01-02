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
  One fork, https://github.com/tib-kpl/MetroidPrimePort, still releases an APK
  per push under the old package id and one steady key of its own, with European
  disc and French language work and a rebuilt graphics dependency. It is one
  maintainer's language fork with almost no outside use, and its issues are
  disabled. Whether it is the successor is the owner's call. This entry tracks a
  successor, so a sweep keeps it while the original stays gone: search for a
  re-hosted repository or a maintained fork. Promote when the owner accepts that
  fork, or another maintained one publishes Android APK releases and passes the
  usual checks.
- **a3DO** - https://github.com/izzy2lost/a3DO.
  An MIT 3DO emulator from izzy2lost, whose work is in the packs. Its release
  pipeline publishes to Google Play, and the repository has no releases.
  Promote when a release carries an Android APK.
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
- **MOTHER 3 (Mother3Recomp)** - https://github.com/josiahg2502-glitch/Mother3Recomp.
  A gbarecomp-based recomp with one APK per release under a stable asset name,
  from a brand-new account with many quick recomps. The repository sets a
  development-suffixed package id and signs releases with a debug certificate.
  Promote when the account has a sustained history and the package id is final.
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
  and a self-updater limited to its own package. It has a sustained history
  under one key, but on Android it has almost nothing to play: no catalog title
  ships an Android core, and games arrive as bundles the user builds on a
  computer. Promote when its catalog offers games that run on Android.
- **God of War III (gow3_android)** - https://github.com/zFitness/gow3_android.
  A GPL fork of gow3_pc (now SpartanPort) on FEXCore and the shadPS4 renderer
  with wide outside use. Its standalone APK releases changed package id and
  signing key repeatedly and have stopped; its releases now carry only a
  package for the author's nixport host app (https://github.com/zFitness/nixport).
  nixport's alpha APK releases keep the package id `ro.cobrabm.fexdroid`,
  inherited from an earlier FEX launcher, and request all-files storage and
  package installation. Its main branch carries only documentation and says the
  source is not public yet, although a release tag carries a GPL source
  snapshot. Promote when nixport publishes its source openly and its releases
  have kept installing over one another for a sustained period.
- **wootbeer's other Android ports** - https://github.com/wootbeer.
  Descent-Android, Descent2-Android, gsrandroid and its DOS ports, and
  warecomp (Worms Armageddon), from the snprecomp author, whose account has a
  rapid stream of almost entirely AI-written recomps and ports. snprecomp is in
  the packs; each of these is vetted on its own when promoted. The Descent
  ports ship per-ABI APKs and have mixed debug-signed builds into their release
  stream, and gsrandroid has changed its signing key between releases without
  notice. Promote when a port has a sustained history of releases under a
  stable key.
- **Pokemon Snap (Snap64Recomp)** - https://github.com/JackandBeans/Snap64Recomp.
  A GPL N64 recomp from a dedicated, heavily AI-assisted account, with one APK
  per release signed with a private key. It requests all-files storage, and its
  README describes Android as run on a single phone.
  Promote when it has a sustained history.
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
  the self-updater, pointed at its own releases. It has not merged upstream's
  latest feature release. A fork tuned for one device is
  worth carrying when that device is popular. Promote when it has a sustained
  history and keeps pace with upstream OpenMW-DS releases.
- **Need for Speed: Most Wanted (MostWanted-Android)** - https://github.com/RanggaCasper/MostWanted-Android.
  A GPL static recomp of the Xbox game on XboxXBE-Recomp, from an established
  account, with one APK per release, wide outside use and outside
  contributors, but a young, AI-assisted history. It requests all-files storage
  for its game folder; its update checker only links to its own releases. The
  same author's Black-Android, on the same Android host, is in the packs. The
  same author's ShaolinMonks-Android
  (https://github.com/RanggaCasper/ShaolinMonks-Android, an MIT port of Mortal
  Kombat: Shaolin Monks on the same host) has the same shape and waits on the
  same terms. Promote when it has a sustained history and releases keep
  installing over one another.
- **Banjo-Tooie (Tooie Recompiled)** - https://github.com/Frostie77/Tooie-Recompiled.
  An N64Recomp and RT64 port, well documented with device reports and only the
  internet permission, but from a brand-new account in a single burst of
  commits. Its release builds add a `.release` package suffix.
  Promote when it has a sustained history and outside use.
- **Final Fantasy VII (FF7Recomp)** - https://github.com/bhuiyah/ff7-recomp-android.
  A GPL static recomp of the Steam PC game on pcrecomp and FFNx, compiled on the
  device from the user's own copy, with one APK per release under a stable
  signing certificate and an AYN Thor bottom-screen view. It is almost entirely
  AI-written and unreviewed, from a small account. It signs in to Steam, by
  browser or by password and Steam Guard code, and stores the refresh token
  unencrypted, and its install permission serves a self-updater without a digest
  check and an installer for a third-party guide app, and it requests all-files
  storage. A catalog lists it, so it is denied meanwhile. Promote, by removing
  the denial and categorizing it, when it has a sustained history and outside
  use.
- **Final Fantasy IX (FF9Recomp)** - https://github.com/bhuiyah/ff9-recomp-android.
  A GPL port from the FF7Recomp author with the same code: it stores a Steam
  refresh token unencrypted, its self-updater has no digest check and also
  installs a third-party app, and it requests all-files storage. A catalog
  lists it, so it is denied meanwhile. Promote, by removing the denial and
  categorizing it, when it has a sustained history and the updater verifies
  what it installs.
- **Final Fantasy VIII (FF8Recomp)** - https://github.com/bhuiyah/ff8-recomp-android.
  A GPL port from the FF7Recomp author with the same code: it stores a Steam
  refresh token unencrypted, its self-updater has no digest check and also
  installs a third-party app, and it requests all-files storage. A catalog
  lists it, so it is denied meanwhile. Promote, by removing the denial and
  categorizing it, when it has a sustained history and the updater verifies
  what it installs.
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
  internet permission. It comes from a new account, the source repository holds
  only per-release drops, and its APKs are debuggable and signed with a test
  key. Promote when it has a sustained history.
- **Doubutsu no Mori e+ (afe-port)** - https://github.com/cailet0422/afe-port.
  A native port of the Japanese GameCube release on the author's afe-decomp and
  ACGC-PC-Port, run from the user's own disc image, with one APK per release
  beside desktop builds and a self-updater for its own releases; the port is MIT
  and the decompilation CC0. It has a young, heavily AI-written history with
  little outside use, and its README says the Android build has been checked on
  an emulator and not yet enough on real devices. Promote when the history is
  sustained.
- **Naruto: The Broken Bond (Android Port)** - https://github.com/1nsec/Naruto-The-Broken-Bond-Android-Port.
  A GPL Android port of the broken-bond Xbox 360 recomp on the ReXGlue SDK, for
  Adreno GPUs, requesting only vibrate, from a brand-new, almost entirely
  AI-written history of alpha and beta releases. Releases are signed with an
  alpha keystore whose password is committed to the public repository.
  Promote when it has a sustained history.
- **Xenra** - https://github.com/Yebot32/xenra.
  A GPL Original Xbox and Xbox 360 emulator on xemu and Xenia Edge, with one
  APK per release, split between two accounts, that once sold a Patreon-gated
  build. Its released package id keeps changing and does not match the one in
  the repository, whose app source no longer follows the releases. Promote when
  the package id holds across several releases, releases are built from the
  published source, and the ownership is settled.
- **Resident Evil 4 Wii (RE4Wii-Android)** - https://github.com/PotatoRecomp/RE4Wii-Android.
  A GPL static recomp on WiiCompiled, run from the user's own disc, with one APK
  per release, from a young organization with an entirely AI-written history.
  Release builds are signed with a debug key that has held across releases, it
  requests all-files storage, and its install permission serves a self-updater
  that checks GitHub's asset digest. The same organization's DefJam-FFNY-Android
  waits on the same terms. B2HWii-Android also waits; it passed to a new
  maintainer, who moved it from the shared debug key to a release key of their
  own, so earlier installs need a reinstall. Promote when the history is
  sustained.
- **hakuX-Advanced** - https://github.com/Jdewitz/hakuX-Advanced.
  An unofficial fork of hakuX, which is in both packs, adding shaders, themes,
  mods and trainers, from a young single-author repository that is largely
  AI-written. Its releases carry one APK each and ship the debug build type:
  a package id with a `.themes` suffix, so it sits beside hakuX rather than
  replacing it, marked debuggable and signed with a debug certificate that has
  held across releases. Its install permission serves a self-updater that
  checks GitHub's asset digest, the package name and the installed signer.
  Promote when it has a sustained release history.
- **Dragon Ball Z: Budokai 3 HD and Budokai HD (Dragon Fury)** - https://github.com/dfdx047/Dragon-Fury.
  A port on a ReXGlue PC recomp from the author of Dragon Rage, with one APK per
  release, game code unlocked by the user's own copy and an AI-assisted history.
  It states no license. Its releases moved from a debug key to a release key
  without a rotation proof, so earlier installs need a reinstall, and its
  install permission serves a self-updater that installs from its own releases
  without a digest check. Promote when it has a sustained history under the new
  key.
- **Naruto Shippuden: Ultimate Ninja 5 (Hidden Leaf)** - https://github.com/dfdx047/HiddenLeaf.
  A PS2 static recomp from the author of Dragon Rage with one APK per release
  and no stated license. Releases are signed with a test keystore whose password
  is committed to the public repository, after a first beta under another key,
  and its install permission serves a self-updater that checks the download's
  signer against the installed app. Promote when the history is sustained.
- **Shadow of the Colossus (Colossus Recomp)** - https://github.com/GhostScitSMT/Shadow-of-the-Colossus-Android-Port.
  A closed-source port crediting the Celosia port and PS2Recomp, from a
  brand-new account, tested mainly on the AYN Thor. Releases carry one large APK
  bundling a texture pack, and asset names have changed between releases. An
  in-app updater installs the full APK after checking its package, build number
  and signing key. A catalog lists it, so it is denied meanwhile. Promote, by
  removing the denial and categorizing it, when source is published or the
  account has a sustained history, and the asset name and package id hold.
- **Duo Launcher** - https://github.com/GenKnot/DuoLauncher.
  An MIT dual-screen 3DS-style launcher for the Retroid Pocket Duo from a new
  Android author, with one APK per release signed with a locally generated key.
  It requests all-files storage, usage access and the microphone, and runs a LAN
  web server for file and API-key transfer. Its install permission serves a
  self-updater that can fetch its own release through third-party GitHub
  mirrors and checks a digest only when the release notes carry one. Promote
  when it has a sustained release history and outside use; it would also need a
  single-scoped denial.
- **Pokemon Platinum (pokeplatinum-thor)** - https://github.com/SilasMayes/pokeplatinum-thor.
  A fork of the pokeplatinum decomp with a lower-screen companion, from a
  brand-new account, requesting all-files storage to read a folder the user
  picks. Releases are signed with a keystore committed with its password, and
  the repository mixes a numbered Android build, a rolling prerelease and PC
  builds. Promote when the history is sustained.
- **ShulkDS** - https://github.com/NaiSenshin/ShulkDS.
  An LGPL dual-screen Minecraft Java client on Horizon and Starling with one APK
  per release, from a young project. It signs in to a Microsoft account and
  requests all-files storage, the microphone and package installation, for a
  self-updater that checks the release's checksum file. A catalog lists it, so
  it is denied meanwhile. Promote, by removing the denial and categorizing it,
  when it has a sustained history and outside use.

- **Gameplay** - https://github.com/intercontinentalmassacre/Gameplay.
  A GPL fork of GameNative, which the packs carry, with its own package id and
  one APK per release, from a young account with no outside issues or
  contributors. It signs in to Steam, GOG, Epic, Amazon and itch and requests
  log reading and the microphone, but neither all-files storage nor package
  installation in its published build. Its frame-generation component is built
  from a private submodule. Its history is sustained. Promote when it has
  outside use.
- **WalkThor** - https://github.com/nerf-herder-29/WalkThor.
  An MIT AYN Thor frontend and home screen from a single-repository account
  created with the project, with no outside issues or contributors. It uses an
  accessibility service, a notification listener and media projection, and
  installs updates for other emulators as well as itself. Promote when the
  author has a track record of outside use.
- **ThorDirStat** - https://github.com/ajhockey88/ThorDirStat.
  A storage analyzer with source but no license, written in one day by an
  account whose handheld projects all started in one burst. It requests
  all-files storage and, through Shizuku, deletes files and installs its own
  updates. Promote when it has a sustained history and outside use.
- **Resident Evil 2 (RE2DS)** - https://github.com/mesho3d/RE2DS.
  A modified Dolphin for RE2 with a map and inventory on the second screen,
  published as a single source dump with one release on an old Dolphin base.
  Promote on a second release that shows it is maintained.
- **Super Mario Bros. 35 (bros35)** - https://github.com/gminustwo/bros35.
  An MIT static recomp from the msr2ds author, with one Android APK per release
  beside desktop builds, signed with an SDK debug key that has held across
  releases. Its README says the Android build has not been tried on a phone and
  may not boot, an open pull request reports the released APK failing on a
  current Adreno GPU, and the game code is built on a computer and copied over.
  Promote when a released APK is reported to run on a device.
- **Dragon Ball Z: Burst Limit (Dragon-Burst)** - https://github.com/dfdx047/Dragon-Burst.
  A port from the author of Dragon Rage, whose work is in the packs, with one APK
  per release and a sustained history under one debug key. It states no license,
  and its install permission serves a self-updater without a digest or signer
  check. Promote when a license is stated, or the owner waives that condition.
- **Machlator** - https://github.com/K1rAQu/Machlator.
  An MIT runtime that runs Apple-silicon macOS games natively on Android from
  the user's own copies, which grew out of the now archived CyPort-Android
  (Cyberpunk 2077). It comes from a young repository in a rapid burst of
  releases with some outside contributors, and is tested on one phone. Each
  release carries the main APK beside two variants that reuse the package names
  of other apps (a benchmark and a mobile game) to lift device performance
  limits, so an entry would need to exclude them. It signs in to Steam, Epic
  Games and GOG to download games, downloads Valve's Steam client and GPU
  drivers, and requests all-files storage and package installation, the latter
  for a self-updater limited to its own release APK with a digest, package and
  key check. Promote when it has a sustained history.
- **Mario Kart Wii (DriftDroid)** - https://github.com/dorPXP/driftdroid.
  A GPL Android port of the WiiCompiled static recomp with Retro Rewind and
  online play, run from the user's own disc. It is a personal fork whose
  release builds are signed with a debug certificate, and prerelease test
  builds share the repository. Promote when it has a sustained history and
  releases keep installing over one another.
- **Final Fantasy VI (AtmaRecomp)** - https://github.com/GeigeeTech/AtmaRecomp.
  A GPL static recomp of the Steam release with a dual-screen companion and mod
  launcher, from a brand-new history of rapid releases. It requests all-files
  storage and package installation, the latter for a self-updater that checks
  the release's SHA-256, and offers an experimental Steam sign-in for downloads,
  achievements and cloud saves. Releases moved from the debug key to a release
  key with a rotation proof. A catalog lists it, so it is denied meanwhile.
  Promote, by removing the denial and categorizing it, when the history is
  sustained.
- **OMORI (OmoriDS)** - https://github.com/Plus-Cloud/OmoriDS.
  A native dual-screen port with no stated license and a brand-new history. It
  signs in to Steam to download the game, requests all-files storage and
  package installation, and updates itself. A catalog lists it, so it is denied
  meanwhile. Promote, by removing the denial and categorizing it, when a license
  is stated and the history is sustained.
- **Tomb Raider I-III Remastered (Thor Raider)** - https://github.com/NiceKaleido/Thor-Raider-1-3.
  A dual-screen port that translates the Steam build's x86-64 code on the
  device, with no stated license and a brand-new history. It requests all-files
  storage and package installation. Its signing key changed once, early on. A
  catalog lists it, so it is denied meanwhile. Promote, by removing the denial
  and categorizing it, when a license is stated and the history is sustained.
- **Super Smash Bros. Brawl (BrawlRecompiled-Android)** - https://github.com/RenaeTheRaven/BrawlRecompiled-Android.
  A WiiCompiled-based recomp whose released APK is an on-device builder that
  compiles the game from the user's disc, with a brand-new history. Its README
  states the GPL for the runtime and no license for its PC tools. Official
  releases moved from a debug key to a release key, so earlier installs need a
  reinstall. A catalog lists it, so it is denied meanwhile. Promote, by removing
  the denial and categorizing it, when the history is sustained under the new
  key.
- **Zakuroishi** - https://github.com/Sekyleky/Zakuroishi.
  An Android frontend for the Zakuro 3DS recompiler whose emulator is MIT but
  whose interface in the published APKs is closed source, with nightly
  prereleases beside its versioned APK releases and little outside use. Its
  install permission serves a self-updater that checks the release's checksum
  file, the package name and the signing key.
  Promote when it has outside use.
- **Banners-Turnip** - https://github.com/The412Banner/Banners-Turnip.
  Automated Mesa Turnip builds for Adreno GPUs in adrenotools zips, with public
  build scripts, from an author with upstream Mesa commits. It tracks the
  StevenMXZ builds already in the packs and publishes several releases a day,
  so a track-only entry would notify constantly. Promote if it moves to
  periodic or stable releases.
- **TurnipZ (turnip-sd865-z)** - https://github.com/AlexSanz0902/turnip-sd865-z.
  An AI-assisted Turnip build aimed at the Adreno 650 and 740, tested on the
  Retroid Pocket 5 and AYN Thor, in adrenotools zips. The repository carries
  only a README and the releases, not its patches or build script. Promote when
  it publishes its patches or build script, or has a sustained history and
  community recommendation.
- **turnip-faux123-driver** - https://github.com/faux123/turnip-faux123-driver.
  A Turnip build for the Adreno 830 (Odin 3) from a long-standing kernel
  developer, in adrenotools zips. Its patches and build live in a private
  companion repository, and the StevenMXZ builds already cover the Adreno 8xx.
  Its history is sustained and its downloads have grown. Promote when its patches
  are public or it gains clear community adoption.
- **Grand Theft Auto 2 (Grand Theft Auto 2 Recompiled)** - https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled-Android.
  An MIT and GPL static recomp of the PC executable, compiled on the device from
  the user's copy of the freeware release, with one APK per release and only
  the vibrate permission. It comes from an account with a recent burst of quick
  recomp repositories and no longer track record. Promote when the account has a
  sustained history.
- **Resident Evil 6 (re6-recomp)** - https://github.com/MithrandirTheBrave/re6-recomp.
  A GPL native port of the Switch version on mhrise-recomp, with one APK per
  release under its own package id and release key, built in CI. It comes from a
  new single-repository account whose history starts with this project, and it
  requests all-files storage. Promote when the account and release stream show a
  sustained history under the same key.

- **Elden Ring (Elden Native)** - https://github.com/0xm3trix/elden-native.
  An MIT runtime for the Switch 2 and PS4 editions on Banana Native and
  Daedalus, from a brand-new single-repository account with wide outside
  interest, with one APK per release under a stable asset name. Its releases are
  debuggable and debug-signed, under one key and package id. It requests
  all-files storage, and its install permission serves a self-updater that
  checks the release's SHA-256. Promote when the release stream has a sustained
  history.
- **Castlevania: The Dracula X Chronicles (AljibaXC-Recomp)** - https://github.com/GreenStrangerJr/AljibaXC-Recomp.
  A GPL PSP static recomp with one APK per release beside desktop builds and
  only the vibrate permission, from a new single-repository account.
  Promote when the account has a sustained history.
- **Resident Evil HD Remaster (RE1-Remake-Recomp-Android)** - https://github.com/CM586x/RE1-Remake-Recomp-Android.
  A few beta APK releases from a new account; the repository holds only a
  README, a license and a logo, with no source. Promote when source is published
  or the provenance is established.
- **Max Payne 2 (mp2-androidevolved)** - https://github.com/codepdbh/mp2-androidevolved.
  A PC recomp from codepdbh, whose ports are in the packs, with an arm64 APK and
  an experimental armv7 APK per release and all-files storage for the user's PC
  game data. Its README confirms only the start of the first level on a device,
  with shooting and saving unconfirmed. Promote when the README reports combat
  and saving working on a device.
- **Hitman 2: Silent Assassin (hitman2-android-evolved)** - https://github.com/codepdbh/hitman2-android-evolved.
  A PC port from codepdbh, whose ports are in the packs, with preview releases
  signed with the public debug key. Its README verifies only the menus and the
  tutorial mission. Promote when the README reports saving and play past the
  first missions.
- **Five Nights at Freddy's (FNaF Redone)** - https://github.com/Maddex712/fnaf-redone-again.
  An MIT port from Maddex712, whose FNaF 2 and FNaF 3 are in the packs, with
  single- and dual-screen play, one APK per Android release beside Windows
  prereleases, and a self-updater that checks GitHub's digest. Its package id
  carries a `.preview` suffix. Promote when a release ships under a final
  package id.
- **Catherine: Full Body (catherine-recomp)** - https://github.com/IamWilmar/catherine-recomp.
  A GPL native port of the Switch game with one APK per release, all-files
  storage, limited to Adreno 650 devices and played only into the first stages,
  from an account that published ten similar early ports at once. Promote
  when it reports full playthroughs and has a sustained history.

- **Alpine** - https://github.com/AlpineBuilds/alpine-releases.
  A GPL app that runs Switch and Switch 2 games on nxnative and Banana Native
  code, with a companion per game and its source attached to each release. It
  comes from an account with no earlier track record, and every release is a
  prerelease signed with a debug certificate that has held across them. It
  requests all-files storage, and its install permission serves a self-updater
  that checks the release's SHA-256. A catalog lists it, so it is denied
  meanwhile. Promote, by removing the denial, categorizing it and opting into
  prereleases, when the release stream has a sustained history.
- **Cherry Native** - https://github.com/skoghostz/cherry-native.
  A GPL app that runs Switch and Switch 2 games, joining Peanuts Native and
  Asterwake code under one interface, from a single-repository account with no
  earlier track record. Its history has diverged far from the Peanuts Native
  repository it forks. Releases are debuggable builds signed with a debug
  certificate that has held across them, and it requests all-files storage; its
  install permission serves a self-updater that checks the release's SHA-256.
  Each release carries Standard, Legacy and Mali APKs under one package id, so
  an entry needs a filter that excludes the other two. Promote when the release
  stream has a sustained history.
- **OMORI (Omori Dual Space) and In Stars and Time (ISAT-android)** - https://github.com/jvdwijk/Omori-Dual-Space
  and https://github.com/jvdwijk/ISAT-android. MIT ports by one author that run
  the PC game files in a WebView with a dual-screen companion, with one APK per
  release and brand-new release histories. Both offer a Steam sign-in, whose
  token they encrypt with an Android Keystore key, and request all-files storage
  and package installation, the latter for a self-updater that checks the
  signing key. A catalog lists them, so they are denied meanwhile. Promote, by
  removing the denials and categorizing them, when the history is sustained.
- **Metroid Prime Trilogy (Prime Recomp)** - https://github.com/linkfromhyrule/prime-recomp.
  A GPL recomp that translates the Wii disc's code on the device and runs it on
  Dolphin and PrimeHack, with a live map on the second screen and no storage,
  network or install permission. It comes from a brand-new single-repository
  account. A catalog lists it, so it is denied meanwhile. Promote, by removing
  the denial and categorizing it, when the account and releases have a sustained
  history.
- **Cairn (Cairn for Android)** - https://github.com/saardude/cairn-android.
  An MIT recomp of the Steam version, built on the device, with a second-screen
  companion and all-files storage, from an account with no earlier track record.
  Its README reports play through the opening only. A catalog lists it, so it is
  denied meanwhile. Promote, by removing the denial and categorizing it, when
  the history is sustained.
- **Paper Mario: Color Splash (Paint Splash)** - https://github.com/SomeComputerGuy/paintsplash.
  An MPL-2.0 recomp that plays on one or two screens, from an account with no
  earlier track record. It requests all-files storage, network access and
  package installation, the latter for a self-updater that checks the release's
  SHA-256, package name and signing key. Releases also carry an x86_64 APK,
  which an entry would exclude. A catalog lists it, so it is denied meanwhile.
  Promote, by removing the denial and categorizing it, when the history is
  sustained.
- **Bayonetta 3 (bayo3-recomp)** - https://github.com/aoxzh/bayo3-recomp.
  A GPL static recomp of the Switch game, built on the device from the user's
  dump, with one APK per release beside desktop builds under one key, from an
  account with no earlier work in the packs. It requests all-files storage, and
  its install permission serves a self-updater that checks only the download's
  size. Its public history is snapshots of a private repository. Promote when it
  has a sustained history.
- **Xenogears (Xenogears PC)** - https://github.com/EtherAura/xenogears-pc.
  A GPL native port on the author's own decompilation of the PlayStation game,
  with arm64 and x86_64 APKs per release under one package id and key, so an
  entry would exclude the latter. Its install permission serves an opt-in
  self-updater that checks a signed manifest. Promote when it has a sustained
  history.
- **Jet Set Radio Future (Jet2)** - https://github.com/2Jet2Set/Jet2.
  A source port on the group's own decompilation of the Xbox game, with one APK
  per release beside desktop builds, from a new organization that states no
  license and has removed the files of its earlier releases. Its install
  permission serves a self-updater that checks only the download's size on
  Android. JSRF Unleashed, a separate project, is in the packs. Promote when it
  has a sustained history.
- **Mario Kart DS (MKDSrust)** - https://github.com/CameronStorer/MKDSrust.
  A GPL recomp and decompilation with USA and Europe APKs under one package id
  and only the internet permission. Its APKs span a few days, and its newest
  release carries only tools that build an APK on a computer. Promote when
  releases carry APKs again and the history is sustained.
- **Elden Ring (Elden DS)** - https://github.com/Hargels/elden-DS.
  An MIT fork of Elden Native, which waits above, that adds a map, quick slots
  and checklists on the second screen, under its own package id, from an account
  with little earlier work. Its releases are debuggable and test-signed under
  one key, and it requests all-files storage and package installation. A catalog
  lists it, so it is denied meanwhile. Promote, by removing the denial and
  categorizing it, when it has a sustained history and keeps pace with Elden
  Native.
- **Tales of Symphonia (Competing Worlds)** - https://github.com/MolotovMan1263/competingworlds-recomp.
  A GPL recomp on a Dolphin-based runtime, built on the device from the user's
  own discs, with one APK per release beside a Windows build under one key, from
  a single-repository account with no earlier track record. It requests neither
  all-files storage nor package installation. A catalog lists it, so it is
  denied meanwhile. Promote, by removing the denial and categorizing it, when
  the history is sustained.
- **RimWorld (RimDroid Dual)** - https://github.com/TomLucas1996/RimDroidDual.
  A GPL fork of RimDroid that moves the game's interface to the second screen,
  under its own package id, from an account with no earlier track record. It
  signs in to Steam and GOG to download the game and requests all-files storage
  and the microphone. A catalog lists it, so it is denied meanwhile. Promote, by
  removing the denial and categorizing it, when the history is sustained.
- **NieR:Automata (Nier Duo)** - https://github.com/permanentperegrine/nier-automata-duo.
  An MIT fork of nier-android, whose author stopped maintaining it, that adds a
  companion screen and performance work, with one APK per release under one key,
  from an account with no earlier track record. It requests all-files storage
  but no network access. A catalog lists it, so it is denied meanwhile. Promote,
  by removing the denial and categorizing it, when the history is sustained.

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
- **Super Smash Bros. Ultimate DS (peanuts-native fork)** - https://github.com/elliott-groves/peanuts-native.
  A one-person fork of Peanuts Native, which the packs carry, whose releases are
  prerelease test builds for a third-party online service. Denied.
- **ArmadaLive** - https://github.com/FabianZettl/armadalive. A Qt app for
  Armada OS, Linux on the AYN Thor; no Android app.
- **General media clients for the AYN Thor** - SquareDS (Spotify and YouTube
  Music), ThorStream (Twitch), Bluejay (a Grayjay fork), Thor Reader, Giraffic
  and ThorSport. The packs do not carry general media clients, even dual-screen
  ones.
- **ThorTracker** - https://github.com/esko997/thortracker. A chiptune tracker
  for making music, not a game, emulator or handheld utility.
- **Recompia (969981)** - https://github.com/969981/Recompia. An unused sync
  copy of Dittobyte/Recompia, which is in the packs.
- **Nine Sols Recomp** - https://github.com/nydal91/ninesolsrecomp. One of a
  burst of quick recomp repositories from one account, mostly without license
  or use.
- **SMZ3 Universe** - https://github.com/doctor-utsugi/smz3-universe. A ROM
  randomizer and tracker; ROM patching is out of scope.
- **Recompa** - https://github.com/kalasyan/recompa. A port store that installs
  and deletes third-party apps from a catalog its author controls; port stores
  are out of scope, since they duplicate what the packs do with broader reach.
- **K11MCH1/AdrenoToolsDrivers** - https://github.com/K11MCH1/AdrenoToolsDrivers.
  Releases have stopped and its build workflows were removed, and it bundles
  Qualcomm driver blobs extracted from devices; the StevenMXZ builds replace it.
- **Weab-chan/freedreno_turnip-CI** - https://github.com/Weab-chan/freedreno_turnip-CI.
  A Turnip build script whose releases have stopped; the StevenMXZ and
  whitebelyash builds in the packs continue it.
- **Qualcomm 8 Elite driver repackagers** - https://github.com/crueter/GameHub-8Elite-Drivers,
  https://github.com/zoerakk/qualcomm-adreno-driver. Proprietary driver blobs
  pulled from GameHub's CDN, whose app is excluded on provenance.
- **Balemunis-Aurora** - https://github.com/Balemuni/Balemunis-Aurora. A
  Turnip build with unverifiable claims, no published source and no recent
  releases.
- **erpiopio's standalone Dragon Ball Z ports** - BuusFury-Thor,
  DragonBallZLegacyOfGokuI-Thor and Legacy-of-Goku-II-Android at
  https://github.com/erpiopio. Covered by LegacyTrilogy-Thor, which is in the
  packs and bundles all three.

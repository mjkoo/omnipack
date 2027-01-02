# Maintained app curation

## Pack tracking entries

The RJNY/Obtainium-Emulation-Pack tracking entry (`904332840`) is excluded from
both exports by a denial of its project URL in `config/deny.json`. RJNY remains
an app catalog source, and its attribution and fixture provenance are retained.
This exclusion survives upstream refreshes and removes the tracker from the
individual app catalog too.

If you imported an older pack, manually remove that tracking entry in Obtainium
if it remains after re-import. Removing the tracker does not remove the emulator
apps it accompanied. Export exclusion does not guarantee deletion on a device.

### Tracking omnipack itself

Both packs include the same track-only GitHub entry, **Omnipack Updates**
(`809443320`). Like every track-only entry it carries the Track Only
[category](composition.md#categories). It follows the numeric title of the owned
`continuous` prerelease.
Publishing a changed verified pair uploads both JSON assets before editing the
shared revision and digest record. Served digests are checked before deciding
to leave, repair or advance the release; repair uploads both assets without
advancing the revision. There is no post-upload readback. A notification means
the collection may have changed for either variant, not which pack changed.

After an update notification, acknowledge the tracker update in Obtainium,
download the appropriate pack, and import it again through **Settings >
Import/export > Obtainium import**. Re-importing applies current app definitions;
the tracker cannot synchronize them automatically. Keep using the same variant
unless you are intentionally changing device type.

Raw-main downloads remain the ordinary consumer links:

- [single-screen JSON](https://raw.githubusercontent.com/mjkoo/omnipack/main/dist/single-screen.json)
- [dual-screen JSON](https://raw.githubusercontent.com/mjkoo/omnipack/main/dist/dual-screen.json)

The rolling release also exposes stable asset links:

- [single-screen release asset](https://github.com/mjkoo/omnipack/releases/download/continuous/single-screen.json)
- [dual-screen release asset](https://github.com/mjkoo/omnipack/releases/download/continuous/dual-screen.json)

Release asset replacement is non-atomic; see [publication visibility and recovery](publishing.md#release-digest-record-and-served-asset-check).

Offline verification validates the complete pair, including this tracker, without
querying releases. After confirmed main publication or a verified no-op, release
synchronization requires an owned release seed. A missing seed fails that release
stage with bootstrap guidance while preserving the successful main outcome.
Omitting the tracker is not a valid way to satisfy either contract. Device import,
unchanged polling, revision-change notification, acknowledgement, and re-import
behavior still require separate device acceptance. Acceptance also covers both
stable JSON downloads. Passing controlled tests does not complete device or
live publication acceptance.

## Quiver-discovered ports

[Quiver game ports](quiver-ports.md) describes how Quiver's ports rank against
other sources. Their names and settings are
overlay records and their categories are category map keys, so a catalog refresh
keeps them. To exclude an app from both packs regardless of source, deny its
project URL in `config/deny.json`.

## Port setup

User-facing notes live in [app notes](app-notes.md). An app gets one only when
the pack's configuration or combination of apps changes what a user sees, such
as MetroidArch sharing RetroArch's directories or a rolling channel tracked by
date. Requirements the upstream project documents, such as game data, logins or
supported devices, are not restated; the catalog links each project. Add or
update a note in the same change as the overlay or extra that causes it.

## Version-policy observations

Release metadata and APK manifests were revalidated on 2026-09-09 UTC.
These dated observations support configuration choices. Current structural
verification does not repeat metadata resolution or APK inspection, or establish
installation, re-import, signature or device behavior. The policies below describe
intended Obtainium behavior; regression tests protect exported configuration.

## Policies

Cinderbox is an explicit extra in both variants, named Cinderbox, by Ekyso,
in PC Ports. It uses numeric release tags and standard detection, excludes
prereleases (including build-dependency releases), and is installable. The
observed 0.8.1 APK has versionCode 113. No release pin or extraction is used.

BanjoRecomp and SymphonyRecomp extract `[0-9]+(?:\.[0-9]+)+`, group `0`,
from release tags. Obtainium evaluates this extraction; a missing match does
not block structural pack verification or nightly publication. Symphony's observed tags yield distinct 0.9, 0.9.1, 0.10 and
0.10.1 versions. This treats trailing `b` as a channel label; a future
stable/beta pair sharing a numeric version requires revisiting the policy.
RPCSX retains v20250425 unchanged.

CTR, Shipwright, Vita3K, XenDroid, Ludashi, Cmod, Mjolnir and Spore (spore-re)
explicitly set only `versionDetection: false`. Their complete source versions
remain intact. Source polling, installation, background checks and
notifications remain enabled; this does not turn them into track-only entries.
Shipwright's v9.0.2, v9.0.2P1 and v9.0.2P2 must remain distinguishable even
though the inspected APK reports 9.0.2. Vita3K's build number is distinct
from its APK version. Date tags, commit hashes, hotfix markers and Cmod's
labels likewise require preserving source identity. Every Spore APK reports
version 0.1 whatever its release tag.

LEGO Island Portable (isle-portable) publishes every build under one rolling
`continuous` tag, so it sets `releaseDateAsVersion: true` with
`versionDetection: false`; Obtainium treats the two as mutually exclusive.
Silent Hill Decomp replaces the assets of one long-lived `crossplatform-beta`
release without republishing it, so it also sets
`useLatestAssetDateAsReleaseDate: true`. That date covers every asset, so an
upload of only another platform's build also registers as an update.

Where a release carries APKs for different apps or a different device's build
beside the intended one, a filter in its overlay record or extra selects the
intended asset by name.
Skate 3 Mobile's filter `^(?!.*-debug[.]apk$).*[.]apk$` excludes the debug
build, which is listed first. Moonlight keeps the non-root build, X360 Mobile
and SleepManager keep the main app rather than their companion apps (which
declare their own packages), GameNative keeps the non-XR build,
DroidDeck excludes the variants built under other apps' package names, and GT3
Revisited keeps the phone build rather than the Meta Quest build, which
declares the same package. Paper Cut publishes one APK per disc region, each
declaring its own package, so its filter excludes the EU and JP builds and its
id is the US build's. Metroid Fusion (metroid-fs-recomp) and Metroid: Zero
Mission (metroid-zm-recomp) publish one APK per ROM region in the same way, so
their filters exclude the other regions and their ids are the US builds'.
Terraduo Companion, Skies of Arcadia Legends: Recompiled, Final Fantasy
Dimensions: Recompiled, the PSPRecomp Vice City Stories and Liberty City Stories
builds, Kingdom Hearts 358/2 Days (khdays-358-android), BOTWRecompAndroid,
TOTKDroid, Raitchi, Xenolith, Fractal, Moon Dancer and RetroDX flag every
release as a prerelease, so their entries opt into prereleases.
BOTWRecompAndroid also excludes the variant built under a benchmark app's
package name, and reSA Android Evolved and FreedomUniteRecomp exclude their
32-bit ARM builds, which share the arm64 build's package. Releases whose APKs
are alternative builds of one app for different Android versions, regions or
preferences, such as ARMSX2 and Simpsons Hit and Run, keep every alternative, so
Obtainium asks which one to install. Filters exclude the unwanted asset rather
than spell out the wanted name, so an upstream rename surfaces as an install
prompt instead of a silent fallback to an older release.

Halo: Combat Evolved (OpenCE) ships its APK inside `halo-android-release.zip`,
beside debug and other platforms' zips, so it sets `includeZips` and names that
zip. Naming the asset is the exception to the rule above: every asset is a zip,
and only one holds the release APK. It sets `fallbackToOlderReleases: false`, so
an upstream rename surfaces as a missing-asset error rather than a fallback, and
`versionDetection: false`, because its `build-N` tags do not match the APK's
version name.

Ratchet & Clank: A Crack in Time (RACiT) ships its APK inside
`RACiT_Android_<version>.zip`, beside desktop launcher zips, so its overlay
record sets `includeZips` and names that zip, as Halo does. Many releases carry
only the desktop launchers, so it keeps fallback to older releases on: Obtainium
walks back to the newest release whose assets match the filter, which skips the
early releases that ship the Android build as a 7z. It sets
`versionDetection: false`, because the APK's version name does not follow the
release tags.

Gravity Rush 2 (GR2port) ships its APK inside a zip whose name ends in
`.Android.zip`, beside one zip per desktop system, so it sets `includeZips` and
names that ending, as Ghostship does. Early releases carry no Android zip, and
fallback to older releases, left at its default, skips them. It sets
`versionDetection: false`, because the APK's version name is a build date and
commit, not the release tag.

Persona 3 Reload (P3Reload-DS) ships its APK inside a zip that is the release's
only asset, so its overlay record sets `includeZips` and needs no filter.

Final Fantasy X/X-2 HD Remaster (Recomp) flags every release as a prerelease, so
its overlay record opts into prereleases. Its `foldertest` releases are test
builds under another package id, so a release title filter excludes them.

RJNY and codm both list ARMSX2, and the dual-screen pack prefers codm's entry,
which carries only defaults. Its overlay record repeats RJNY's id, name and
nightly settings, so both packs track the same nightly build.

ICO (ICO Dual Screen) sets `versionDetection: false`, because its
`thor-build-N` tags do not match the APK's version name.

Halo: Combat Evolved (Chupathingy) ships its APK inside
`chupathingyce-android64-release.zip`, beside zips for desktop systems and
servers, and its install guide announces a bare APK named
`Chupathingy-<version>-Android-arm64.apk` for later releases. It sets
`includeZips`, and its filter accepts either form by the word Android while
excluding debug builds.

Kingdom Hearts 358/2 Days (khdays-358-android) prefixes its tags with
`android-`, so it extracts the version from the first digit on, which equals the
APK's version name. Mario Party 6 (Starlit Party) and RetroDX set
`versionDetection: false`: Starlit Party's APK version name appends a commit to
the tag, and RetroDX's does not follow its `dev-N` tags.

Thor XIV Companion and Legacy Trilogy (LegacyTrilogy-Thor) set only
`versionDetection: false` in their overlay records: Thor XIV Companion's APK
carries its own version line apart from the plugin-driven release tags, and
Legacy Trilogy's APK version name does not match its release tag.

Candidates that do not yet meet the bar for addition are recorded in the
[watchlist](watchlist.md) with what would promote them.

Winlator-Ludashi's RJNY entry (`com.winlator.ludashi`) ships as
`com.winlator.vanilla` through an overlay `id` patch on its project URL and
selects the asset whose name contains `vanilla`. Its
[releases](https://github.com/StevenMXZ/Winlator-Ludashi/releases) ship three
builds: the vanilla build declares `com.winlator.vanilla`, the package RJNY's
`bionic-vanilla` filter installed through v3.1.h, while the Ludashi and Redmagic
builds declare other apps' package names (`com.ludashi.benchmark` and
`com.tencent.ig`) to trigger vendor performance profiles. The v3.1.h, v4.0 and
v4.1 vanilla APKs share one signing certificate and versionCode 20, so the
vanilla build continues an existing installation.

## Wrong package ids

A source sometimes lists an app under a package id that differs from the one its
APK declares. Obtainium saves every imported record under its `id`, never
matching by URL, and after installing an APK that declares another id it
re-saves the installed app under the APK's id. So while an entry's shipped id
differs from its APK's, every pack import after installation adds a
never-installed duplicate beside the installed app, or Obtainium reports an id
error. Pack re-import is the normal update flow, so the duplicate recurs.

When Obtainium shows such a duplicate or an id error, fix the entry by hand with
a `patch.id` record on the app's project URL in `config/overlay.json`, setting it
to the id the installed APK declares, exactly as a name or an APK filter is
fixed:

```json
{"url": "https://github.com/example/app", "patch": {"id": "org.example.app"}}
```

No tooling reads APKs to find these ids; the symptom on a device is the signal.
The patch changes only the rendered id. Families, denials, pins and overlay
matching still use the source's id and URL. An `id` patch is refused at a URL
whose rules split it into several families.

Every published pack app carries `allowIdChange: true`, so an entry whose id is
still wrong installs and adopts its APK's id instead of failing. Pack entries
therefore do not keep Obtainium's id-change protection: Obtainium clears the
flag only when an install actually changes the stored id, and every import or
re-import of the pack sets it back to `true`. If an upstream build later
declares a different package id, Obtainium adopts it rather than reporting an
id change.

Two limitations are accepted. An overlay record applies to every selected entry
at its URL, so a setting meant for only one of several families at a split URL
belongs in that build's source rather than the overlay. And an `id` patch cannot
fix a family whose single-screen and dual-screen selections at one URL are
different APKs with different real ids: one of them keeps a wrong id, and its
symptom is the recurring duplicate after each re-import. No current family has
this shape.

## Manifest evidence

Each link identifies the inspected primary APK asset. Source ids, observed
source versions and manifest values are also retained in the
[regression evidence](../tests/fixtures/curation/README.md). Where an APK
package differs from the source id, the pack ships the APK's package, either
because the selected entry's source already lists it or through an overlay `id`
patch on that project URL.

| Source id | Source version | APK package | APK versionName | APK versionCode | Primary asset |
| --- | --- | --- | --- | --- | --- |
| `com.aure.banjorecomp` | `android-v0.1.1` | `com.aure.banjorecomp` | `0.1.1` | 101 | [APK](https://github.com/AurelioB/BanjoRecomp-Android/releases/download/android-v0.1.1/BanjoRecompiled-v0.1.1-Android-ARM64.apk) |
| `com.sergiomanzur.sotnrecomp` | `android-v0.10.1b` | `com.blacklabelhq.sotn` | `0.10.1` | 12 | [APK](https://github.com/sergiomanzur/SymphonyRecomp/releases/download/android-v0.10.1b/SymphonyRecomp-Android-Beta-0.10.1.apk) |
| `com.simon358.ctrnative` | `Android-Build4` | `com.ctrnative` | `1.0` | 1 | [APK](https://github.com/Simon358/ctr-native-android/releases/download/Android-Build4/CTR-native-android.26.07.2026.apk) |
| `com.waterdish.shipwright` | `v9.0.2P2` | `com.dishii.soh` | `9.0.2` | 8 | [APK](https://github.com/Waterdish/Shipwright-Android/releases/download/v9.0.2P2/soh.apk) |
| `info.cemu.cemu` | `Cemu 0.5` | `info.cemu.cemu` | `0.5` | 1 | [APK](https://github.com/SSimco/Cemu/releases/download/0.5/Cemu-0.5.apk) |
| `org.citron.citron_emu` | `2026-04-27` | `org.citron.citron_emu` | `0237a9b88` | 1 | [APK](https://github.com/citron-neo/emulator/releases/download/2026-04-27/app-mainline-release.apk) |
| `org.citron.citron_emu` | `2026-04-27` | `org.citron.citron_emu` | `0237a9b88` | 1 | [APK](https://github.com/citron-neo/emulator/releases/download/2026-04-27/Citron-28560-Android-8.Elite-Lyb.apk) |
| `net.rpcsx` | `v20250425` | `net.rpcsx` | `20250425` | 1 | [APK](https://github.com/RPCSX/rpcsx-ui-android/releases/download/v20250425/rpcsx-release.apk) |
| `org.vita3k.emulator` | `4093` | `org.vita3k.emulator` | `0.2.1` | 21 | [APK](https://github.com/Vita3K/Vita3K-builds/releases/download/4093/vita3k-4093-257464af-android.apk) |
| `xendroid.compose` | `XenDroid-0b11201` | `xendroid.compose` | `0b11201` | 1 | [APK](https://github.com/rfandango/XenDroid/releases/download/XenDroid-0b11201/XenDroid_Release_0b11201.apk) |
| `com.winlator.ludashi` | `v3.1.h` | `com.winlator.vanilla` | `3.1` | 20 | [APK](https://github.com/StevenMXZ/Winlator-Ludashi/releases/download/v3.1.h/bionic-vanilla.apk) |
| `com.winlator.ludashi` | `v4.1` | `com.winlator.vanilla` | `4.1` | 20 | [APK](https://github.com/StevenMXZ/Winlator-Ludashi/releases/download/v4.1/vanilla-build.apk) |
| `com.winlator.cmod` | `cmod_v13.1` | `com.winlator.cmod` | `Cmod-v13.1` | 20 | [APK](https://github.com/coffincolors/winlator/releases/download/cmod_v13.1/Winlator-Cmod-v13.1.1.apk) |
| `info.cemu.cemu` | `CEMU Android v0.5.2: Graphic Packs Custom Root Fix` | `info.cemu.cemu` | `0.5.2` | 52 | [APK](https://github.com/SapphireRhodonite/Cemu/releases/download/0.5.2/Cemu.DualScreen.0.5.2.apk) |
| `info.cemu.cemu` | `2.6.097020d-0.0.1` | `info.cemu.cemu.watermelonu` | `2.6.097020d-0.0.1` | 100 | [APK](https://github.com/SapphireRhodonite/Cemu/releases/download/2.6.097020d-0.0.1/WatermelonU-2.6.097020d-0.0.1.apk) |
| `xyz.blacksheep.mjolnir` | `v0.2.7a-hotfix` | `xyz.blacksheep.mjolnir` | `0.2.7a` | 20 | [APK](https://github.com/blacksheepmvp/mjolnir/releases/download/v0.2.7a-hotfix/Mjolnir-v0.2.7a-hotfix.apk) |
| `com.game.cinderbox` | `0.8.1` | `com.game.cinderbox` | `0.8.1` | 113 | [APK](https://github.com/Ekyso/Cinderbox/releases/download/0.8.1/Cinderbox-v0.8.1.apk) |
| `xendroid.compose` | `XenDroid-c4f6863` | `xendroid.compose` | `c4f6863` | 1 | [APK](https://github.com/rfandango/XenDroid/releases/download/XenDroid-c4f6863/XenDroid_Release_c4f6863.apk) |

## Unresolved identity and selection findings

### Minish Cap publisher transition

As observed on September 23, 2026, the dual-screen pack retains
[Sam's v1.2 release](https://github.com/samyost1/tmc-android/releases/tag/v1.2)
for `dev.picori.tmc`. The single-screen pack selects
[Project Picori v0.9.3](https://github.com/999sian/tmc/releases/tag/v0.9.3).
The maintained extra follows stable `tmc-multi-android-v<version>.apk`
assets rather than pinning this observed release. It keeps version detection
enabled and excludes archives and prereleases. The dual-screen pack retains
Sam's second-screen map, quests and inventory panel.

For a new Picori installation, supply your own supported Minish Cap ROM and
select it through the app's ROM picker. Picori's
[release notes](https://github.com/999sian/tmc/releases/tag/v0.9.3) describe
multi-region support; this pack has not validated it on a device. Sam's
[setup instructions](https://github.com/samyost1/tmc-android/blob/7dbd15b797e60c2a6d9f8517bff782b2e70c67a4/README.md#install)
require a user-supplied ROM and describe known EU text limitations.

The inspected APKs declare versionName/versionCode `0.8.3`/`80300` and
`0.9.3`/`90300`, respectively. Sam's numerically higher release tag does not
describe the Android version ordering.

The released APKs have different signing-certificate SHA-256 fingerprints:

- Sam: `3e9d065e36d575e0907aad30ea8e817a1bc1fffadb86c4edfcdd038a43eaa202`.
- Picori: `0982f3b7135a317d7185140fe35e805ab7f070aba930662161e1679771088458`.

Both verify with APK signature schemes v1/v2 and have no observed rotation
lineage. Matching package IDs and Picori's higher version code therefore do
not support an ordinary in-place update from Sam. A fresh installation is
not yet documented here as a supported save-preserving migration.

The unresolved step is a complete Android backup-and-restore route for
existing Sam saves before removing its same-package installation. Both tagged
sources prefer app-specific external storage and can fall back to private
storage. Android [removes app-specific files on uninstall](https://developer.android.com/training/data-storage/app-specific).
Sam's save-profile copies remain in that same app directory; they are not an
independent backup. The single-screen selection targets new installations;
no save-preserving uninstall and reinstall procedure for an existing Sam
install is documented.

[Picori's release source](https://github.com/999sian/tmc/blob/eebb319fa4aa55c18c93de598bc0910d0608f25b/port/port_save.c)
contains legacy save-layout conversion. A host-only synthetic USA save-slot
check preserved the original backup and produced valid converted checksums,
but did not establish Android file access, restoration of real saves or
gameplay continuity. The migration must also account for regional and named
profiles and any sidecar data; quicksave states are not proven portable.
[Sam's save-import report](https://github.com/samyost1/tmc-android/issues/11)
and [autosave report](https://github.com/samyost1/tmc-android/issues/20)
remain open. These reports describe limitations, not proof that every save
fails. No device validation was performed.

### Other unresolved findings

CTR retains the manifest-backed `com.ctrnative` identity and variant-specific
sources. The later [installed-source reconciliation](source-reconciliation.md)
corrects Symphony and Shipwright plus the other reviewed installed identities,
replaces Ghostship with its official Android release, and removes retired Super
Metroid. Its reputation-plus-basic-vetting policy retains Symphony and OpenMW-DS.
An `id` correction does not itself require replacing an installed APK.

[XenDroid releases](https://github.com/rfandango/XenDroid/releases) exposed
XenDroid-c4f6863 during refresh; its inspected manifest has the matching hash
and unchanged package identity. Its published timestamp (2026-08-14 11:11 UTC)
is earlier than 0b11201 (16:33 UTC), so date sorting still selects 0b11201.
Both observations are recorded.

## Limits and maintenance

The [pinned installed-version reconciliation](https://github.com/ImranR98/Obtainium/blob/v1.6.14/lib/providers/apps_provider_lifecycle.dart)
can reconcile descriptive versions with numeric installed versions. A format
warning alone therefore does not prove re-import thrash. Source tracking can
still show a one-time update after re-import; external installation may not
update Obtainium's recorded source version. Replacing an asset under an unchanged
source version is not detectable through source-version comparison.

The codm and Quiver generators read only their upstream lists; normal builds
consume the committed catalogs.
Structural checks retain setting types without evaluating patterns, versions or
release availability.

Generated catalogs are held only to validity, composition, building and
verifying, and canonical bytes. Category coverage, meaning uncategorized
families and stale category keys, is reported by the build rather than failed
by tests, so a catalog-only proposal that adds or removes a project needs no
other edit to pass.
Investigate changed source behavior in Obtainium and record new observations
with their dates and provenance.

Policies take effect on the next import. Rollback restores the previous extras
and overlay and rebuilds both files.

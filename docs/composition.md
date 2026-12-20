# Pack composition

Each output contains at most one selected build per logical app family. Families
form after family rules and denials, over the candidates that remain in at least
one pack after denials. A candidate's family is keyed by its project URL, in a
normalized host-and-path form such as `github.com/owner/repo`: every candidate
at one URL that no rule places elsewhere belongs to the family named by that
URL, whichever source lists it and whatever package id it carries. A shared
package id joins nothing, so two repositories that reuse one package id stay
separate families unless a rule joins them.

Maintained rules assign explicit families named `app:<name>`. A family rule
claims its selector's whole URL: when every family rule at a URL names one
family, every candidate at that URL belongs to it. When rules at one URL name
different families, each covers only the candidates there carrying its
selector's package id, and any other build at that URL stays in the URL's
family; that is how melonDS stable and nightly, which RJNY lists at one
repository, ship as two apps. Rules at different URLs naming one family join
those URLs, as the Minish Cap, CTR and Dusklight rules do. The exported
Obtainium records carry each selected build's package id as its source supplied
it, or as an overlay patches it; family and source-selection metadata remain
internal.

## Baseline and dual-screen builds

Every build is either a baseline build or a dual-screen build, and every build
is a candidate for both packs: a build's kind is a preference, never an
exclusion. Absent a pin, the single-screen pack prefers a family's baseline
builds and the dual-screen pack its dual-screen builds, and each pack falls back
to the other kind when the family has none of its own. So a family's
dual-screen build replaces its baseline build in dual, a family with only
baseline builds uses one in both packs, and a family with only a dual-screen
build, as an app only codm supplies has, ships it in both. Only the owner's
[denials](#denials-and-patches) keep a build out of a pack.

Each source alone decides which kind a build is:

- BBoi by asset: standard-asset records are baseline builds, and dual-asset
  records are dual-screen builds;
- codm entries are always dual-screen builds;
- Quiver entries are always baseline builds;
- RJNY by its export flags: an entry only in the dual-screen export is a
  dual-screen build, any other entry it keeps is a baseline build, and an entry
  excluded from export or marked out of both exports is dropped;
- extras by `"dualScreen": true`, which makes the extra a dual-screen build;
  without it, an extra is a baseline build.

No candidate rule or other composition setting changes a build's kind.

Source records from every catalog and extras must not carry top-level `family`
or `variant`, even with null values. Ingestion rejects those fields with the
source, entry and field identified. Composition policy in
`config/composition.json` owns app families and per-pack selection; editing that
policy does not repair an invalid source record.

Ingestion keeps any `overrideSource` string an entry declares; a non-string
fails with the source and entry identified, and an empty or whitespace-only
string counts as no declaration. An entry that declares none is GitHub for a
github.com repository and GitLab for a gitlab.com project, and otherwise has no
source type, leaving detection to Obtainium. A URL declared GitLab is kept as
written, self-hosted instances included. Rendering fills default settings only
for GitHub, GitLab and HTML entries; an entry of any other type, or of none,
keeps exactly its own settings. The README catalog labels an entry without a
source type by its URL host. Dropped RJNY entries are not normalized, so they
are not validated. Other unmodeled fields pass through unchanged. The extras
adapter consumes `dualScreen` to set the build's kind, so it never reaches that
extra's rendered record; on upstream records it is an ordinary unmodeled field.

A valid pin comes first: it selects the one candidate it names ahead of kind
preference and source precedence. Nothing else makes a pack select a build of
the other kind over an available build of its own. Among builds of one kind,
source precedence is extras, RJNY, Quiver, BBoi, then codm-generated entries.

Different candidates of one family can tie at the winning rank, typically two
builds one source lists at one repository that no rule separates. The build does
not fail: it publishes the tied candidate whose import record, as ingested and
serialized canonically, sorts first, so input order never decides, and records a
same-rank tie finding naming the family, pack, tied candidates and winner. Pin
one of them or give each its own family rule.

To keep a family's baseline build in dual in place of its dual-screen build, pin
the baseline build for dual. This works even when the two share a project URL,
as the BBoi Zelda 3 and Harvest Moon 64 builds do, where a denial could not
remove one without the other. A denial removes every build at its project URL
from the packs it names and leaves the family's builds at other URLs selectable,
so an app is absent from a pack only when no selectable build of its family
remains there. Minish Cap's family joins Picori's baseline extra with the BBoi
builds at another repository; the extra wins single by source precedence while
the BBoi dual build wins dual.

Every entry in a committed generated catalog joins the candidate set and
competes with the other builds of its family through the rules above.

## Candidate policy

`config/composition.json` requires integer `schemaVersion: 1`, `candidates` and
`pins` arrays, and accepts an optional [`categories`](#categories) object.
Unknown fields and invalid selectors fail, and so does a JSON object key
repeated anywhere in the file, which `pack build`, `pack verify` and the offline
gate all reject naming the key rather than letting one occurrence win. Candidate
rules require `match` and a nonempty rationale, and may carry `family`; any
other field fails as unknown. A rule never changes a package id or a build's
kind, which come only from the build's source. A rule with only a rationale
records why a candidate matters and changes nothing. Track-only entries are
ordinary candidates: a rule may give one a family, and split rules separate a
tracker from an app sharing its URL. Without them, a dual-screen tracker build
at an app's URL joins the app's family and, being a dual-screen build, replaces
the app in dual.

A match names original `source`, `origin`, `id`, and project `url`. Sources are
`rjny`, `bboi`, `extras`, `codm` and `quiver`. Their origins are
`rjny-catalog`, `bboi-standard-asset` or `bboi-dual-asset`, `extras`,
`codm-generated` and `quiver-generated`.
Project URLs use the shared normalization rule. A rule matches one candidate's
source identity exactly once, and two rules projecting different families onto
one package id at one URL fail.

A complete policy joining a baseline build and a dual-screen build at different
repositories, with a dual pin that keeps the baseline build in dual, has this
shape:

```json
{
  "schemaVersion": 1,
  "candidates": [{
    "match": {"source": "bboi", "origin": "bboi-standard-asset", "id": "org.example.app", "url": "https://github.com/example/app"},
    "family": "app:example",
    "rationale": "The standard build of the example app"
  }, {
    "match": {"source": "codm", "origin": "codm-generated", "id": "org.example.app.ds", "url": "https://github.com/fork/app-ds"},
    "family": "app:example",
    "rationale": "The dual-screen fork of the same app"
  }],
  "pins": [{
    "family": "app:example", "variant": "dual",
    "match": {"source": "bboi", "origin": "bboi-standard-asset", "id": "org.example.app", "url": "https://github.com/example/app"},
    "rationale": "Maintainer-selected dual build"
  }]
}
```

A pin names `family`, `variant`, `match`, and `rationale`. Its family is the
`app:` family its candidate belongs to, or otherwise its candidate's normalized
project URL. The referenced candidate must exist, belong to the family, and
not be denied in the pin's pack; a denial naming only the other pack leaves the
pin valid. A denial does not disable a contradictory pin silently; the build
fails. A pin on a candidate denied in every pack fails on that denial, since the
candidate belongs to no family. When the rules at the pinned candidate's URL
place it in an `app:` family, a pin naming a different family fails when the
policy loads; any other pin names the family its candidate forms, which the
build checks.

## Categories

Every category in a pack comes from one fixed set, spelled as RJNY and BBoi
spell them so that imported categories merge with the ones users already have:
Emulator, PC Emulation, Decomps/Recomps, PC Ports, Frontend, Utilities,
Streaming and Track Only.

A category says what runs the game on the device, not which game it is or
whether the app adds a second screen:

- **Emulator**: an emulator core runs the original binary, including a fork
  built around one game.
- **Decomps/Recomps**: native code rebuilt from a console, handheld or mobile
  version of a game, by decompilation, static recompilation or
  reverse-engineered reimplementation.
- **PC Ports**: native code for a game whose port is built from its PC version:
  source ports, engine reimplementations, wrappers, and decompilations or
  recompilations of a PC executable.
- **PC Emulation**: Windows binaries run through a compatibility layer such as
  Wine or Box64.
- **Frontend**: a launcher for many games or emulators.
- **Utilities**: an app that ships no game runtime of its own, such as a
  companion, a host for a separately installed game, or a system tool.
- **Streaming**: a client for games running on another machine.
- **Track Only**: every track-only entry, assigned by the build.

Decomps/Recomps and PC Ports split on the version a port is built from, not on
its technique: a recompiled PC executable is a PC port, and a decompiled
console game is a decomp even when its repository calls itself a PC port. A
game released on several platforms takes the version whose files the port
requires.

The policy's optional `categories` object maps a family name, an `app:<name>` or
a normalized project URL, to one category from the set other than Track Only:

```json
"categories": {
  "app:ctr": "Decomps/Recomps",
  "github.com/igawa6/dualsouls": "PC Ports"
}
```

A value that is not one of the categories above other than Track Only, a
non-string value, or a key that is neither an `app:` name nor a project URL
already in normalized form with a host and a path fails policy loading with the
key identified. A full `https://` URL, a GitHub URL with uppercase letters
(normalization lowercases only GitHub paths), or a family name typed without
`app:` is therefore caught rather than left stale.

After overlays apply, every selected entry in each pack gets its categories in
this order:

1. An entry whose final settings carry `trackOnly: true` carries exactly Track
   Only, whatever its source or the map says.
2. Otherwise, an entry whose family the map names carries exactly the mapped
   category.
3. Otherwise, the entry keeps the categories its source supplied that belong to
   the set, other than Track Only, in source order. Anything else, such as
   BBoi's Dual Screen, is dropped, and an entry left with none carries no
   category.

The map is keyed by family, so a mapping survives a fork switch and covers both
packs. Only map an app whose source categories are missing or wrong; most
sources already use the set's spellings. Generated codm and Quiver
entries carry no source category, so each one the packs select needs a map
key. Overlays cannot set categories.

Neither outcome below fails the build; the build report lists both, and
`pack report` displays them:

- `uncategorizedFamilies`: each family whose selected entry ended with no
  category, naming exactly the packs where that happened. Each pack selects its
  own winner, so a family can be uncategorized in dual only. Such an entry
  carries no category in that pack, and the README catalog lists it under
  "Other" only when it is the family's presenting entry, which is the
  single-screen one when the family has one. Add a `categories` key for the
  family.
- `staleCategoryAssignments`: each map key that set no selected entry's
  category, because no pack selects that family or every selected entry of it
  is track-only. Remove or correct the key, for example after a family rename.

## Denials and patches

Each denylist record contains a project `url` and a `reason`, and may contain
`packs`, a nonempty list of distinct pack names, `single` and `dual`; a record
without `packs` applies to both packs. It removes every candidate at that
normalized project URL from each pack it names before selection, whichever
source supplied it and whatever package id it carries, and leaves candidates at
other URLs selectable even when they share a family or a package id. A
candidate denied in one pack keeps its family and stays selectable in the
other; one the denials at its URL remove from every pack forms no family. Any
other field, or any other `packs` value, fails with the record identified. An
unmatched denial is reported as stale but does not fail the build. A repository
rename escapes a denial of its old URL; deny the new URL too.

The overlay file contains an array of `{url, patch}` records. A record patches
every selected entry at its normalized project URL, in every pack that selects
one. A losing candidate cannot satisfy a record. Two records with one normalized
URL fail, and so does a record that matches no selected entry, so a fork switch
must deliberately update its patches. A record applies to every selected entry
at its URL, including the entries of different families where rules split that
URL; a setting meant for only one of them belongs in its source.

Patches retain recursive JSON Merge Patch, including null deletion of allowed
fields. The protected fields are exactly `url`, `overrideSource`, `family`,
`variant` and `categories`; patches cannot assign or delete them, including by
null deletion. Every other field is patchable. Whole-app removal uses the
denylist, and categories use the [category map](#categories). A non-array
overlay fails with an array-shape error.

A patch key may not contain a `.` or a `/`, whether it is a top-level key or a
key of an object nested in the patch such as `additionalSettings`; such a key
fails the build and `pack verify` naming the record and the key. Keys inside
array values are part of the value and are not checked. The build report names
each patch key by its dotted path, the keys along it joined with `.`, and the
nightly alerts join that path to the project URL with `/`, so the two
characters would let two keys share one name. A patch may not be empty or hold
an empty object at any level: a record with no keys left is removed, not
emptied, and one that patches nothing fails the build and `pack verify` naming
the record.

A patch may set `id` to a nonempty string, which is how a source's wrong package
id is fixed by hand; [curation](curation.md#wrong-package-ids) describes when.
The patched id changes only the rendered entry: family formation, denials, pins
and overlay matching still read the source's id and URL, while the repeated-id
record, offline verification and the README catalog see the patched id. An `id`
patch is accepted only at a URL whose candidates form one family. A record
patching `id` at a URL whose rules name different families fails when the
overlay and policy load, in `pack build` and `pack verify` alike, naming the
record and the families.

Valid denylist and overlay records are arrays keyed by project URL:

```json
[
  {"url": "https://github.com/example/retired", "reason": "No supported build"},
  {"url": "https://github.com/example/companion", "reason": "Second-screen panel only", "packs": ["single"]}
]
```

A family whose only builds are dual-screen builds reaches the single-screen pack
too. When such an app is pointless or broken on one display, or duplicates an
app single already carries, a single-scoped denial keeps it out, with the reason
recorded in `config/deny.json`. A dual-scoped denial likewise keeps a baseline
build out of dual.

```json
[{"url": "https://github.com/example/app", "patch": {"id": "org.example.app", "additionalSettings": {"versionDetection": false}}}]
```

To keep an app out of a pack, deny every project URL its family's builds sit at
in that pack, or in both.

After overlays apply, the build also records each package id that more than one
selected entry of one pack carries, with those entries' families and normalized
URLs. Obtainium stores imported apps by package id and would keep only one of
them. The usual cause is a baseline original and a dual-screen fork at another
repository that share a package id: with no rule joining their URLs, both
families reach both packs. The fix is a family rule putting the entries in one
family, so each pack selects its preferred build, or correcting the overlay `id`
patch that produced the repeat. Each repeat raises a
[maintenance alert](alerts.md).

Two more records report owner overrides that no longer change what a catalog
would publish. Neither changes selection or output, and neither fails the
build; `pack report` displays both and the nightly alerts raise an issue for
each (see [maintenance alerts](alerts.md)).

An overlay patch key changes nothing when, for every selected entry the record
applies to in every pack, the entry's published form is the same with and
without that key alone: the published form is the entry as rendering publishes
it, with the settings defaults for its source type filled, a missing `author`
filled and `allowIdChange` forced true. So a value the source now ships, a
setting at its rendering default, `allowIdChange: false`, and a null deleting
an absent key or a defaulted setting all change nothing, while a key that
changes even one pack's entry is live. The build records each record with such
keys, by project URL, with the dotted path of every dead key. To retire one,
delete the key; delete the whole record when none of its keys is live.

An extra is listed by a catalog when its family's selection chose it over a
candidate from another source at the same normalized project URL. The build
records each such extra once, with its URL and published package id, every other
source listing it and, per source, the fields whose published values differ
between the extra and that source's candidate with the same overlay record
applied: top-level fields and settings as `additionalSettings.<key>`, and
`variants` when the two are builds of different kinds, which decides the pack
each is preferred in. A candidate that rendering rejects shows `unpublishable`
in place of its fields: retiring the extra would make the build publish that
candidate and fail. Categories are not compared, since the category map assigns
them. A candidate at another URL in the same family does not list the extra
(replacing another project's build is what such an extra is for), and neither
does a build that rules split into another family, which ships beside it. To
retire a listed extra, move the differing fields the pack still wants into an
overlay record for the URL, delete the extra from `config/extras.json`, and
re-point every composition candidate rule and pin that names the extra's
selector to the catalog candidate's selector, which keeps any family join the
URL needs, or remove the rule or pin when it no longer serves a purpose; a rule
or pin matching no candidate fails the build. A differing `overrideSource` or
`variants` cannot be moved into an overlay: `overrideSource` is a protected
field, and a build's kind is its source's decision, so retiring the extra
accepts the catalog's value for them.

## Build report

`changes` lists the entries added and removed in each pack since the previous
output, each with its package id and normalized project URL, so a move to
another repository with the same id shows as one removed and one added entry.
`selections` records every family's winner in each pack with its package id,
URL, source and origin, the other available candidates it was chosen over, and
one reason: `pin`, `dual-preferred`, `ordinary-fallback` (dual with no available
dual-screen build), or `source` (single-screen precedence, whichever kind the
winner is). `denylistRemovals` lists each denial that removed candidates, once
under its URL with the packs it names and the families it removed, and
`staleExclusions` each denial that matched nothing. `repeatedIds` and
`sameRankTies` hold the nonfatal outcomes described above. `sourceAdmissions`
lists each committed codm and Quiver entry the build admitted, with its source,
URL and committed id. `uncategorizedFamilies` and `staleCategoryAssignments` are
the [category outcomes](#categories). `redundantOverlayKeys` lists each overlay
record with keys that change nothing, with its normalized URL and those dotted
keys, and `extrasListedByCatalog` each extra a catalog lists, with its URL,
published package id and, per listing source, the differing fields, as
[denials and patches](#denials-and-patches) describes; both are sorted by URL,
the extras then by package id. A build that fails before categories are
assigned records all four empty, along with the repeated-id list, while its
stage and error say the checks did not run. `offlineVerification` holds the
offline gate's status, its errors in `findings`, and its nonfatal findings in
`nonfatalFindings`. For example:

```json
{
  "schemaVersion": 7,
  "status": "success",
  "changes": {"single": {"added": [{"id": "org.example.app", "url": "github.com/example/app"}], "removed": []}, "dual": {"added": [], "removed": []}},
  "selections": [{
    "family": "app:example", "variant": "dual", "id": "org.example.app",
    "url": "https://github.com/example/app", "source": "bboi",
    "origin": "bboi-standard-asset", "reason": "pin",
    "considered": [{"source": "codm", "origin": "codm-generated", "id": "org.example.app.ds", "url": "https://github.com/fork/app-ds"}]
  }],
  "denylistRemovals": [{"url": "github.com/example/retired", "reason": "No supported build", "variants": ["single", "dual"], "families": ["github.com/example/retired"]}]
}
```

The example is abridged; the other build fields remain present in the full
report. A considered candidate records its identity, not why it lost; compare a
losing candidate's settings with the winner's by reading the source catalogs.
`pack report` reads only build reports of the current schema; an older report
must be regenerated with `pack build`.

Offline verification labels each rendered entry with the explicit family the
rules project onto its package id and URL, or otherwise its normalized URL. A
label repeated within a pack is an error. A package id repeated within a pack is
a nonfatal finding, and a family present in only one pack is no finding. It also
checks pins, against the overlay-patched id at the pin's URL, entries at URLs a
denial names in their pack, overlay targets, and that every entry carries
`allowIdChange: true`. It does not check a build's kind, which rendered entries
cannot reveal, and it cannot prove source provenance, ranking, presence of
losing upstream candidates, or that patch values were applied. It checks only
that each entry's categories are a list of strings, not that they come from the
[category set](#categories) or that Track Only matches `trackOnly`; composition
enforces both. Composition policy bytes participate in input fingerprints;
changed inputs or a different supported verifier identity make evidence stale. A
verification report with any schema other than the current one requires
regeneration with `pack verify`.

The README catalog labels the rendered packs the same way, pairs single and dual
entries with equal labels and writes one row per pair or unpaired entry. Rows
sharing a label are never merged. Catalog generation fails when a label repeats
within a pack.

Selected-project metadata failure prevents publication. It never switches to a
family alternative. Existing configured fallback among releases of the selected
project is unchanged. Nightly does not edit composition policy.

## Migration and rollback

Different package identities may leave an old Obtainium entry and installed app
alongside the replacement. Export Obtainium settings and back up app data before
migration. Inspect the package/project transition, import the target pack, and
verify the intended repository and package. Only remove an old entry or app after
checking the replacement and preserving any needed data. Re-import and installation
must be tested on a device; metadata success does not prove either.

Rollback restores implementation, policy, overlay schema, and both output files
as one compatible revision. Restoring JSON does not undo installations or restore
removed app data.

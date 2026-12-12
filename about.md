# Object IDs Editor

Ships the full **documented** Geometry Dash object ID table (IDs 1-4539), with per-version histories,
skipped IDs, black-object / slope / color-trigger mappings, and special-ID notes,
as a reference resource bundled inside the `.geode` package.

Shows a main-menu button that opens an info dialog with the reference summary.

## What this is / is not

- This mod packages the **community-documented** object ID table from the
  [Library of Geometria](https://a-zalt.github.io/gdknowledge/resources/object_ids.html)
  and related sources. RobTop does not publish an official ID-to-name list, so
  every name, category, and mapping is attributed to that source. IDs are not
  freely placeable or fungible.
- It does **not** modify the game's gameplay, the editor's object list, or any
  runtime behavior. It is a reference/information mod.
- The `.geode` binary was **built in this environment** (see README.md for the build story).
  It was not runtime-tested inside the game (no game install here); the menu hook is a standard
  Geode `Modify<MenuLayer>` pattern that only compiles against the SDK.

## How to use the table

- `resources/objects-full.json` inside the package is the reference file — bots, editors, and tooling can parse it.
- `about.md` (this file) is the in-game description.
- `changelog.md` lists the release history.

## What the package ships

- `resources/objects-full.json` — auto-generated, id-keyed index over every documented object
  (name, category, source, notes). Built by `tools/build_object_index.py` from the community
  datasets plus the documented reference — not hand-maintained.
- `objects-lookup.html` — interactive lookup page over the same index (number/name/category search).

Coverage: 903 / 4539 documented (~20%). Entries are labeled by source — `community: *`
(jozsefsallai/GDBrowser) or `documented` (library of geometria) — and never guessed.

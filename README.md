# Object IDs Editor — Geometry Dash Geode mod

Ships the full documented Geometry Dash object ID table (IDs **1-4539**) inside the `.geode`
package as `resources/objects.json`, plus a main-menu button that opens a summary dialog.

## Files

| File | Role |
| --- | --- |
| `objects.json` | The documented ID table (also copied into `resources/`): version history, skipped IDs, black-object/slope/color-trigger/block-outline redirects, known-ID notes |
| `CMakeLists.txt` | Geode project skeleton (official template) |
| `mod.json` | Mod manifest: id `local.object-ids-editor`, version `v1.0.0`, geode `6.1.0`, GD `2.2091` |
| `src/main.cpp` | Menu hook + info dialog button |
| `about.md` / `changelog.md` | In-game description |
| `logo.png` | Mod icon |

## What was verified in this environment

- `objects.json` is valid JSON; `mod.json` parses; the manifest/id/version match the project.
- The data pipeline (`tools/build_object_index.py` / `tools/build_objects_lookup.py`) runs and regenerates
  `resources/objects-full.json` (903/4539 documented) and `objects-lookup.html`.
- **The `.geode` was built from source** (see build story below).
- `mod.json`/`CMakeLists.txt`/`src/main.cpp` mirror the official `template-mods` (`minimal`) project.

## Build story

The mod was built in a Linux sandbox (no GD install) with the officially supported Geode Windows
cross-compile path:

1. `geode sdk install` + `geode sdk install-linux` — cross-toolchain (xwin, Windows SDK, clang-msvc-sdk).
2. LLVM toolchain (clang/lld/llvm-mt) extracted locally (the CLI checks for it in `PATH`).
3. Official prebuilt loader binaries from the Geode v6.1.0 stable release
   (`geode-v6.1.0-win.zip` → `bin/6.1.0/`) — this is what `geode sdk install-binaries` does.
4. `geode build` → `.geode` packaged into `build-win/local.object-ids-editor.geode`
   (PE32+ Windows DLL + resources/objects-full.json + metadata).

Notes on the toolchain bits used (all local, inside `~/.local`, none of it checked into git):
- LLVM 19 binaries extracted from Debian packages into `~/.local/llvm-19/` (no root required).
- The toolchain file passes `SPLAT_DIR`/`HOST_ARCH`/`LLVM_PATH` via env; PATH and LD_LIBRARY_PATH were set accordingly.

The mod was NOT runtime-tested inside the game (no GD install in the sandbox). On your machine:

1. Install clang + lld (Linux: your package manager; Windows: `scoop install llvm ninja`).
2. `geode build` (or the manual `cmake -B build` + `cmake --build build --config RelWithDebInfo` flow).
3. Install the result: drop the `.geode` into your Geometry Dash install's `geode/mods/` folder
   (or use `geode package new` from the project folder).
4. In the game, hold `Shift` on launch if the mod crashes — hold it until the game is loaded.

Note: this project ships a **reference mod**. It does not modify gameplay, the editor, or any
runtime game behavior — it packages the object ID reference and an info button.

## Notes on the data

The object IDs are not published officially by RobTop. Every entry in `objects.json`
(names, categories, mappings, history rows) is taken verbatim from the
[Library of Geometria](https://a-zalt.github.io/gdknowledge/resources/object_ids.html)
and the linked references. Do not treat IDs as canonical facts without that attribution.

## Regenerating the object ID data

The shipped table is **auto-generated**, not hand-entered:

```
python3 tools/build_object_index.py     # merges tools/sources/{blocks,objects}.json + objects.json
                                         # -> resources/objects-full.json
python3 tools/build_objects_lookup.py     # -> objects-lookup.html (interactive search tool)
```

`objects-full.json` is shipped inside the `.geode` package (see `mod.json` -> `resources` -> `files`),
so the mod carries the merged index with the game. `objects-lookup.html` is a searchable page over
every documented ID — number, name, category, notes, source — usable as documentation or
for tooling/external readers. Only 903 of 4539 IDs are documented across both community sources;
the rest are listed as unknown by design.

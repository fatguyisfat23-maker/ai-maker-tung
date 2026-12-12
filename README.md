# Object IDs Editor — Geometry Dash Geode mod

Ships the full documented Geometry Dash object ID table (IDs **1-4539**) inside the `.geode`
package as `resources/objects.json`, plus a main-menu button that opens a summary dialog.

## Files

| File | Role |
| --- | --- |
| `objects.json` | The documented ID table (also copied into `resources/`): version history, skipped IDs, black-object/slope/color-trigger/block-outline redirects, known-ID notes |
| `CMakeLists.txt` | Geode project skeleton (official template) |
| `mod.json` | Mod manifest: id `local.object-ids-editor`, version `v1.0.0`, geode `v6.1.0`, GD `2.2091` |
| `src/main.cpp` | Menu hook + info dialog button |
| `about.md` / `changelog.md` | In-game description |
| `logo.png` | Mod icon |

## What was verified in this environment

- `objects.json` is valid JSON; `mod.json` parses; the manifest/id/version match the project.
- The CLI installed the Geode SDK (v6.1.0, `~/.local/geode-sdk-src`), xwin + Windows SDK cross-toolchain.
- `mod.json`/`CMakeLists.txt`/`src/main.cpp` mirror the official `template-mods` (`minimal`) project.

## What was NOT verified here (build story)

No C++ compiler (clang 19+) is available in this sandbox and no GD installation exists, so the
`.geode` binary was not produced and the game-side hook was not runtime-tested. That is the one
remaining step, and it is on the user's machine with the full game + Geode:

1. Install clang + lld (Linux: your package manager; Windows: `scoop install llvm ninja`).
2. `geode new` / `geode build`, or manually:
   - `export GEODE_SDK=~/path-to-geode-sdk-src` (set by `geode sdk install`)
   - `cmake -B build && cmake --build build --config RelWithDebInfo`
3. Install the result: drop the `.geode` into your Geometry Dash install's
   `geode/mods/` folder (or use `geode package new` from the project folder).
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

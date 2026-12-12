# Audio fix

The game had no music and no sound effects. The cause was in
`game/definitions.rpy`: the game replaced Ren'Py's audio channel update
(`AudioChannel.periodic`) with an old copy from Ren'Py 7.

Ren'Py 8.6 changed `split_filename()` to return 4 values and changed the
`QueueEntry` arguments. The old copy used the Ren'Py 7 forms, so every play
call raised an error. The error was hidden, so the game stayed silent on the
desktop build and the web build.

## The changes

`game/definitions.rpy`
- Removed the old `_m1_definitions__mas_periodic_override` function and the
  line that installed it. Ren'Py 8.6 now runs its own audio channel update.

`game/zz_audio_fix.rpy` (new file)
- Defines `MASAudioData` as a subclass of `renpy.audio.audio.AudioData`.
  Ren'Py 8.6 has this class for audio held in memory, so the game's islands
  audio still works without the old override.

`game/000_py3compat.rpy` (new file)
- Adds `long = int` to the event data checker. The checker listed Python 2's
  `long` type, and Python 3 has no `long`, so the classroom event handler
  stopped with `NameError: name 'long' is not defined`.

`tools/split_web_build.py`
- Adds a version tag to the `game.zip` part names (`game.zip.part00?v=...`).
  A new build gets new URLs, so a browser or a service worker cannot mix old
  and new parts.

## Where to put these files

These are the source files from the build. Copy them back into the game
project before you rebuild:

- `game/definitions.rpy` -> `<project>/game/definitions.rpy`
- `game/zz_audio_fix.rpy` -> `<project>/game/zz_audio_fix.rpy`
- `game/000_py3compat.rpy` -> `<project>/game/000_py3compat.rpy`
- `tools/split_web_build.py` -> `<project>/tools/split_web_build.py`

They stay in `audio-fix/` here and not in the website `game/` folder. The
website serves its `game/` folder, and loose `.rpy` files there can conflict
with the compiled game inside `game.zip`.

After a rebuild, run `python tools/split_web_build.py` and copy
`web-build/game.zip.part*`, `web-build/index.html` and
`web-build/pwa_catalog.json` into this repository.

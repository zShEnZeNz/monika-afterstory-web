# Python 3 fixes for the web build

These changes remove Python 2 code that crashed the game on Python 3 and
Ren'Py 8.6. Each crash raised an error and stopped the game on that path.

## The changes

`game/definitions.rpy`
- The dummy class had `__nonzero__` only. Python 3 uses `__bool__`, so the
  class now has both. Before, `bool(dummy)` was always True.

`game/event-handler.rpy`
- The bookmark list used `filter()`, which returns an iterator on Python 3.
  It is now wrapped in `list()`.

`game/zz_selector.rpy`
- Five calls used `dict.viewkeys()`, which does not exist on Python 3. They
  now use `dict.keys()`, which returns a set-like view.

`game/zz_reactions.rpy`
- `dict.keys()[0]` is not allowed on Python 3. It is now `list(keys())[0]`.
- `random.choice(_map.keys())` needs a sequence. It now gets a `list`.

`game/script-windowreacts.rpy`
- `renpy.random.choice(dict.keys())` needs a sequence. It now gets a `list`.

`game/script-stories.rpy`
- `renpy.random.choice(dict.values())` needs a sequence. It now gets a `list`.

`game/zz_submods.rpy`
- Four `map()` calls returned iterators. The version checker uses `len()`
  and indexes them, so they now return lists.

## Where to put these files

These are the fixed sources from the build. Copy them back into the project
before a rebuild:

- `game/definitions.rpy` -> `<project>/game/definitions.rpy`
- `game/event-handler.rpy` -> `<project>/game/event-handler.rpy`
- `game/zz_selector.rpy` -> `<project>/game/zz_selector.rpy`
- `game/zz_reactions.rpy` -> `<project>/game/zz_reactions.rpy`
- `game/script-windowreacts.rpy` -> `<project>/game/script-windowreacts.rpy`
- `game/script-stories.rpy` -> `<project>/game/script-stories.rpy`
- `game/zz_submods.rpy` -> `<project>/game/zz_submods.rpy`

`game/000_py3compat.rpy` in the `audio-fix` folder also belongs to this set.
It fixes the `long` error in the event data checker.

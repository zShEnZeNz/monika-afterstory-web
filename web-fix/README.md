# Window video fix for the web build

The classroom window used video files for the day, sunset and night masks.
Browsers cannot play them:

- the MP4 files use a codec the browser refuses,
- the MPG files use MPEG-1, which browsers do not support.

Ren'Py logged `Cannot play mod_assets/window/def_night_mask.mp4` and the
window animation was missing.

## The change

`game/zzzz_web_weather.rpy` (new file)
- On the web build only, the four window images use the still fallback
  images that the game already ships (`*_fb.png`).
- The room looks the same, but the window does not animate.
- The desktop build still uses the videos.

## Where to put this file

Copy `game/zzzz_web_weather.rpy` into `<project>/game/` before a rebuild.

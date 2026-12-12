# Web browsers cannot play the classroom window mask videos: the MP4 files
# use a codec the browser refuses, and the MPG files use MPEG-1, which
# browsers do not support. Ren'Py logs "Cannot play ..." and the window
# animation is missing.
#
# The game already has still images for this case (the *_fb.png files).
# On the web build, use the still images for the window instead. The room
# then looks the same, but the window does not animate.

init 950 python:
    if renpy.variant("web"):
        renpy.image(
            "def_weather",
            MASFallbackFilterDisplayable(
                day="mod_assets/window/def_day_mask_fb.png",
                sunset="mod_assets/window/def_sunset_mask_fb.png",
                night="mod_assets/window/def_night_mask_fb.png",
            )
        )

        renpy.image(
            "rain_weather",
            MASFallbackFilterDisplayable(
                day="mod_assets/window/rain_day_mask_fb.png",
                night="mod_assets/window/rain_night_mask_fb.png",
            )
        )

        renpy.image(
            "overcast_weather",
            MASFallbackFilterDisplayable(
                day="mod_assets/window/overcast_day_mask_fb.png",
                night="mod_assets/window/overcast_night_mask_fb.png",
            )
        )

        renpy.image(
            "snow_weather",
            MASFallbackFilterDisplayable(
                day="mod_assets/window/snow_day_mask_fb.png",
                sunset="mod_assets/window/snow_sunset_mask_fb.png",
                night="mod_assets/window/snow_night_mask_fb.png",
            )
        )

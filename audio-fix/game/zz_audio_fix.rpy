# Ren'Py 8.6 has its own AudioData class, which plays audio from bytes.
# MASAudioData was made for this, but the old game code also replaced
# AudioChannel.periodic with a Ren'Py 7 copy. That copy does not work on
# Ren'Py 8.6, and it stopped all sound. The copy is removed in
# definitions.rpy, and this block gives MASAudioData the Ren'Py 8.6 base.

init 999 python:
    class MASAudioData(renpy.audio.audio.AudioData):
        """
        Audio data held in memory. Used by the islands event.

        NOTE: Do not save this in persistent.
        """

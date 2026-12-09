mode: user.hex_dictation
-
# Match anywhere in an utterance, with or without a pause around it
^[<phrase>] hex stop [<phrase>]$: user.hex_dictation_end()
^[<phrase>] hex cancel [<phrase>]$: user.hex_dictation_cancel()

# Catch stray speech so it isn't forced onto the commands above
# (same approach as community/core/modes/sleep_mode_wav2letter.talon)
<phrase>: skip()

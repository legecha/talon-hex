# talon-hex

Control [Hex](https://anoma.ly/hex) dictation by voice from [Talon](https://talonvoice.com), so you can use Hex's transcription without touching the keyboard.

## Commands

| Say | What happens |
| --- | --- |
| `hex start` | Hex starts a locked recording. Talon switches to a mode that ignores everything except the two commands below. |
| `hex stop` | Hex stops and transcribes. The transcript is pasted without "hex stop" (or anything said after it), and Talon returns to command mode. |
| `hex return` | As `hex stop`, then presses Return. |
| `hex command return` | As `hex stop`, then presses ⌘Return. |
| `hex shift return` | As `hex stop`, then presses ⇧Return. |
| `hex cancel` | Hex discards the recording and Talon returns to command mode. |

All of these work anywhere in a sentence, with or without a pause around them.

The return variants save a step after pasting: for example, Return to send a chat message, ⌘Return to send in apps that use it, or ⇧Return for a new line without sending. The key is only pressed if there was something to paste, so an empty recording can't send anything.

If Talon is ever left in Hex dictation mode (for example, if you stop Hex with its own shortcut), say `hex cancel` to get back to command mode.

## How it works

Talon drives Hex through Hex's command-line tool (`hex dictation start | stop --print | cancel`). Hex records and transcribes as normal. Talon only listens for the stop and cancel phrases, then pastes the transcript itself, restoring your clipboard afterwards.

While Hex is recording, Talon is in its own `user.hex_dictation` mode. No other Talon commands are active, and a catch-all swallows everything else you say, so your dictation can't trigger commands.

## Install

Clone this repository into your Talon user folder:

```sh
git clone https://github.com/legecha/talon-hex ~/.talon/user/talon-hex
```

Talon loads it straight away. It doesn't depend on the community command set.

### Hex in a different location

The default path to the Hex CLI is `/Applications/Hex.app/Contents/MacOS/hex`. To change it, add this to any `.talon` file in your user folder:

```talon
settings():
    user.hex_cli_path = "/path/to/hex"
```

## Tested with

- macOS
- Hex 3.4.0
- Talon 1.0.0 with the Conformer D2 speech model

Hex also runs on Linux and Windows, but this hasn't been tested there. Please let me know if you have tested!

## Known limits

- If Talon mishears an end phrase (for example, hearing only "stop" when it's mumbled), nothing happens. Say it again.
- Talon waits for Hex to finish transcribing before it pastes. In testing this has been well under a second.

## Contributing

Contributions are welcome, especially testing on Linux and Windows. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT. See [LICENSE](LICENSE).

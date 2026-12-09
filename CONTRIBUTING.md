# Contributing

Contributions are very welcome: bug reports, testing on other setups, ideas and pull requests.

## Ways to help

- **Test on another platform.** It has only been tested on macOS. If you use Hex on Linux or Windows, please try it and open an issue with what happened, even if it all worked.
- **Report bugs.** Open an issue (see below for what to include).
- **Suggest improvements.** Open an issue to discuss anything bigger than a small fix before you start, so we can agree the approach first.
- **Send a pull request.** Fixes, docs improvements and new features are all welcome.

## Reporting a bug

Please include:

- your operating system and version
- your Hex version (on macOS: `/Applications/Hex.app/Contents/MacOS/hex --version`)
- your Talon version and speech model (both are in Talon's menu)
- whether you use the community command set
- what you said, what you expected, and what happened, including what Talon's subtitles showed
- any related errors from Talon's log (`~/.talon/talon.log` on macOS)

Talon's log can contain things you've said. Check it before pasting and remove anything private.

## Development

1. Fork the repository and clone your fork into your Talon user folder, e.g. `~/.talon/user/talon-hex`.
2. Edit the files. Talon reloads them as soon as you save, so there's no build step.
3. Watch `~/.talon/talon.log` for errors when Talon reloads and when you use the commands.
4. Test the full flow before opening a pull request: `hex start`, `hex stop` (including mid-sentence), and `hex cancel`, and check Talon is back in command mode afterwards.

## Guidelines

- **Keep it self-contained.** It shouldn't depend on the community command set or any other user scripts. Use Talon's own APIs.
- **Keep changes small and focused.** One change per pull request is easier to review.
- **Make user-specific values settings.** For example, paths go in a `mod.setting`, like `user.hex_cli_path`, not hard-coded.
- **Match the existing style.** Follow the code around your change and PEP 8.
- **Update the README** if you change commands, settings or behaviour, and add anything you've tested to "Tested with".

## Licence

By contributing, you agree that your contributions are licensed under the [MIT Licence](LICENSE).

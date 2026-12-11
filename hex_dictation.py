import re
import subprocess

from talon import Module, actions, clip, settings

# Hex transcribes the end phrase too, e.g. "Hex stop." or "hex-shift-return": drop it and everything after it
END_PHRASE = re.compile(r"[\s,]*\bhex[\s-]*(?:(?:command|shift)[\s-]*)?(?:stop|return)\b.*$", re.IGNORECASE | re.DOTALL)

mod = Module()
mod.mode("hex_dictation", desc="Hex is recording; only the end and cancel phrases are active")
mod.setting(
    "hex_cli_path",
    type=str,
    default="/Applications/Hex.app/Contents/MacOS/hex",
    desc="Path to the Hex command-line tool",
)


def run_hex(*args: str) -> subprocess.CompletedProcess:
    hex_cli = settings.get("user.hex_cli_path")
    return subprocess.run([hex_cli, "dictation", *args], capture_output=True, text=True, timeout=30)


def command_mode():
    actions.mode.disable("user.hex_dictation")
    actions.mode.enable("command")


def paste(text: str):
    with clip.revert():
        clip.set_text(text)
        actions.edit.paste()
        # Give the paste time to happen before the clipboard is restored
        actions.sleep("150ms")


@mod.action_class
class Actions:
    def hex_dictation_start():
        """Start a locked Hex dictation and switch to Hex dictation mode"""
        if run_hex("start").returncode != 0:
            actions.app.notify("Hex dictation didn't start")
            return
        actions.mode.disable("command")
        actions.mode.enable("user.hex_dictation")

    def hex_dictation_end(key: str = ""):
        """Stop the Hex dictation, paste the transcript without the end phrase, press key if given and return to command mode"""
        result = run_hex("stop", "--print")
        command_mode()
        text = END_PHRASE.sub("", result.stdout.strip())
        if result.returncode == 0 and text:
            paste(text)
            if key:
                actions.key(key)

    def hex_dictation_cancel():
        """Discard the Hex dictation and return to command mode"""
        run_hex("cancel")
        command_mode()

#!/usr/bin/env python3

import sys

import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gtk, Adw, GLib

from ui import TonefixWindow
from audio import AudioEngine


class TonefixApplication(Adw.Application):
    def __init__(self):
        super().__init__(application_id="ai.opencode.tonefix")
        self.audio = AudioEngine()

    def do_activate(self):
        self.window = TonefixWindow(self.audio)
        self.window.set_application(self)
        self.window.present()


def main():
    app = TonefixApplication()
    return app.run(sys.argv)


if __name__ == "__main__":
    sys.exit(main())

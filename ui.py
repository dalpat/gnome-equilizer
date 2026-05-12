from gi.repository import Gtk, Adw


class TonefixWindow(Adw.ApplicationWindow):
    def __init__(self, audio):
        super().__init__()
        self.audio = audio

        self.set_title("tonefix")
        self.set_default_size(360, 480)

        header = Adw.HeaderBar()
        self.set_content(self._build_content())
        self.add_css_class("toolbar") if hasattr(self, "add_css_class") else None

    def _build_content(self):
        return Gtk.Label(label="tonefix — 3-band headphone EQ")

class AudioEngine:
    def __init__(self):
        self.active = False

    def start(self):
        self.active = True

    def stop(self):
        self.active = False

    def set_band_gain(self, band, gain_db):
        pass

    def bypass(self):
        pass

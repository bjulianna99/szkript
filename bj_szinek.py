
import random
import colorsys

def bj_szinkod(piros, zold, kek):
    return f"#{piros:02X}{zold:02X}{kek:02X}"


class BJPaletta:

    def uj_szin(self, tipus):
        piros = random.random()
        zold = random.random()
        kek = random.random()

        arnyalat, _, _ = colorsys.rgb_to_hsv(piros, zold, kek)

        if tipus == "Világos":
            piros, zold, kek = colorsys.hls_to_rgb(arnyalat, 0.75, 0.6)
        else:
            piros, zold, kek = colorsys.hsv_to_rgb(arnyalat, 0.7, 0.3)

        piros = int(piros * 255)
        zold = int(zold * 255)
        kek = int(kek * 255)

        return bj_szinkod(piros, zold, kek)

        return bj_szinkod(piros, zold, kek)
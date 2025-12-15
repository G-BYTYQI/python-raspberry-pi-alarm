from RPLCD.i2c import CharLCD

class Affichage:
    def __init__(self, adresse=0x27, cols=16, rows=2):
        self.lcd = CharLCD('PCF8574', address=adresse, cols=cols, rows=rows, charmap='A00')
        self.lcd.backlight_enabled = True

    def afficher(self, ligne1="", ligne2=""):
        self.lcd.clear()
        self.lcd.cursor_pos = (0,0)
        self.lcd.write_string(ligne1)
        if ligne2:
            self.lcd.crlf()
            self.lcd.write_string(ligne2)

    def eteindre(self):
        self.lcd.clear()
        self.lcd.backlight_enabled = False

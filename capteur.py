from gpiozero import Button

class CapteurPorte:
    def __init__(self, pin=27, inversion=True):
        self.capteur = Button(pin, pull_up=True)
        self.inversion = inversion

    def est_ouverte(self):
        etat = self.capteur.is_pressed
        return etat if self.inversion else not etat


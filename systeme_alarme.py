import os
from time import time, sleep
from affichage import Affichage
from buzzer import BuzzerAlarme
from capteur import CapteurPorte
from camera import CameraSurveillance
from clavier import Clavier


class SystemeAlarme:
    CODE = "1234"
    DELAI = 30

    def __init__(self):
        self.affichage = Affichage()
        self.buzzer = BuzzerAlarme()
        self.capteur = CapteurPorte()
        self.clavier = Clavier()
        self.camera = CameraSurveillance()

        self.active = True
        self.affichage.afficher("Alarme :", "ACTIVE")
        print("Systeme alarme pret")

    # ------------------ CODE ------------------

    def saisir_code(self):
        self.affichage.afficher("Code :", "")
        code = ""

        sleep(0.3)  # laisse retomber la touche C

        while len(code) < 4:
            touche = self.clavier.lire_touche()
            if touche and touche.isdigit():
                code += touche
                self.affichage.afficher("Code :", "*" * len(code))
                self.buzzer.bip(0.05)
            sleep(0.1)

        return code == self.CODE

    # ------------------ MODES ------------------

    def activer(self):
        self.active = True
        self.affichage.afficher("Alarme :", "ACTIVE")
        self.buzzer.bip(0.3)

    def desactiver(self):
        self.active = False
        self.affichage.afficher("Alarme :", "OFF")
        self.buzzer.bip(0.3)

    def toggle(self):
        if self.saisir_code():
            if self.active:
                self.desactiver()
            else:
                self.activer()
        else:
            self.affichage.afficher("Code faux", "")
            self.buzzer.bip(0.5)
            sleep(2)
            self.affichage.afficher("Alarme :", "ACTIVE" if self.active else "OFF")

    # ------------------ INTRUSION ------------------

    def gerer_intrusion(self):
        self.affichage.afficher("Delai 30s...", "Code requis")
        debut = time()

        video = self.camera.enregistrer_video(duree=5, prefixe="intrusion")

        while time() - debut < self.DELAI:
            touche = self.clavier.lire_touche()
            if touche == "C":
                if self.saisir_code():
                    self.desactiver()
                    if video and os.path.exists(video):
                        os.remove(video)
                    return
            sleep(0.1)

        self.declencher_alarme()

    def declencher_alarme(self):
        self.affichage.afficher("!!! ALARME !!!", "Code requis")

        while True:
            self.buzzer.bip(0.2)
            touche = self.clavier.lire_touche()
            if touche == "C" and self.saisir_code():
                self.desactiver()
                return

    # ------------------ BOUCLE ------------------

    def boucle(self):
        print("Boucle principale lancee")

        while True:
            touche = self.clavier.lire_touche()

            if touche == "C":
                self.toggle()

            if self.active and self.capteur.est_ouverte():
                self.gerer_intrusion()

            sleep(0.05)


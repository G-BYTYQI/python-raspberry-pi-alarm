import os
from time import time, sleep
from affichage import Affichage
from buzzer import BuzzerAlarme
from capteur import CapteurPorte
from camera import CameraSurveillance
from clavier import Clavier
import RPi.GPIO as GPIO


class SystemeAlarme:
    def __init__(self):
        self.affichage = Affichage()
        self.buzzer = BuzzerAlarme()
        self.capteur = CapteurPorte()
        self.clavier = Clavier()
        self.camera = CameraSurveillance()

        self.code_correct = "1234"
        self.code_actuel = ""
        self.alarme_active = True
        self.alarme_declenchee = False
        self.delai_desactivation = 30

        self.affichage.afficher("Alarme :", "ACTIVE")
        print("✅ Système d'alarme initialisé")

    # --- SAISIE CODE ---
    def saisir_code(self):
        self.affichage.afficher("Mot de passe :", "")
        self.code_actuel = ""

        while len(self.code_actuel) < 4:
            touche = self.clavier.lire_touche()
            if touche and touche.isdigit():
                self.code_actuel += touche
                self.affichage.afficher("Mot de passe :", "*" * len(self.code_actuel))
                self.buzzer.bip(0.05)
            sleep(0.1)

        return self.code_actuel == self.code_correct

    # --- CHANGEMENT MODE ---
    def basculer_mode(self):
        if self.saisir_code():
            self.alarme_active = not self.alarme_active
            etat = "ACTIVE" if self.alarme_active else "OFF"
            self.affichage.afficher("Alarme :", etat)
            self.buzzer.bip(0.3)
        else:
            self.affichage.afficher("Code incorrect", "")
            self.buzzer.bip(0.5)
            sleep(2)
            self.affichage.afficher("Alarme :", "ACTIVE" if self.alarme_active else "OFF")

    # --- DECLENCHEMENT ---
    def declencher(self):
        self.alarme_declenchee = True
        self.affichage.afficher("!!! ALARME !!!", "Appuyez sur C")
        print(" ALARME DÉCLENCHÉE")

        while self.alarme_declenchee:
            self.buzzer.bip(0.2)
            touche = self.clavier.lire_touche()
            if touche == "C":
                if self.saisir_code():
                    self.desactiver()
                    break

    # --- DESACTIVER ---
    def desactiver(self):
        self.alarme_active = False
        self.alarme_declenchee = False
        self.affichage.afficher("Alarme :", "OFF")
        self.buzzer.bip(0.3)
        sleep(1)
        print(" Alarme désactivée")

    # --- BOUCLE PRINCIPALE ---
    def boucle(self):
        print("Boucle principale en cours... (Ctrl+C pour quitter)")
        while True:
            touche = self.clavier.lire_touche()

            # Touche C = mode activation/désactivation
            if touche == "C":
                self.basculer_mode()

            # Détection d’ouverture si alarme active
            if self.capteur.est_ouverte() and self.alarme_active:
                self.affichage.afficher("Delai 30s...", "Désactivez vite !")
                self.buzzer.bip(0.1)
                debut = time()
                video_path = self.camera.enregistrer_video(duree=5, prefixe="intrusion")

                while time() - debut < self.delai_desactivation:
                    touche = self.clavier.lire_touche()
                    if touche == "C":
                        if self.saisir_code():
                            self.desactiver()
                            if video_path and os.path.exists(video_path):
                                os.remove(video_path)
                                print(" Vidéo supprimée")
                            break
                    sleep(0.1)
                else:
                    self.declencher()

            sleep(0.05)




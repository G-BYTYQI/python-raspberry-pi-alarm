import RPi.GPIO as GPIO
from time import sleep

class Clavier:
    def __init__(self, rows=[12, 7, 8, 25], cols=[26, 16, 20, 21]):
        # Matrice des touches selon ton clavier réel
        self.KEYS = [
            ["1", "4", "7", "A"],
            ["2", "5", "8", "0"],
            ["3", "6", "9", "B"],
            ["F", "E", "D", "C"]
        ]

        self.ROWS = rows
        self.COLS = cols

        GPIO.setmode(GPIO.BCM)

        # Config des lignes en sortie
        for r in self.ROWS:
            GPIO.setup(r, GPIO.OUT)
            GPIO.output(r, GPIO.LOW)

        # Config des colonnes en entrée
        for c in self.COLS:
            GPIO.setup(c, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

        print("✅ Clavier initialisé")

    def lire_touche(self):
        for i, r in enumerate(self.ROWS):
            GPIO.output(r, GPIO.HIGH)
            for j, c in enumerate(self.COLS):
                if GPIO.input(c) == GPIO.HIGH:
                    touche = self.KEYS[i][j]
                    print(f"Touche détectée : {touche}")

                    # Anti-rebond : attendre que la touche soit relâchée
                    while GPIO.input(c) == GPIO.HIGH:
                        sleep(0.05)

                    GPIO.output(r, GPIO.LOW)
                    return touche
            GPIO.output(r, GPIO.LOW)
        return None

    def cleanup(self):
        GPIO.cleanup()


from gpiozero import Buzzer
from time import sleep

class BuzzerAlarme:
    def __init__(self, pin=17):
        self.buzzer = Buzzer(pin)

    def bip(self, duree=0.1):
        self.buzzer.on()
        sleep(duree)
        self.buzzer.off()

    def sonner(self, duree=0.2, repetitions=10, intervalle=0.2):
        for _ in range(repetitions):
            self.buzzer.on()
            sleep(duree)
            self.buzzer.off()
            sleep(intervalle)

    def arret(self):
        self.buzzer.off()


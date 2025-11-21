from clavier import Clavier
import time

clavier = Clavier()
print("Appuie sur 4 touches (1234 par ex.)")

while True:
    t = clavier.lire_touche()
    if t:
        print("Touche lue :", repr(t))
    time.sleep(0.1)


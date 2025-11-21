from systeme_alarme import SystemeAlarme

if __name__ == "__main__":
    try:
        alarme = SystemeAlarme()
        alarme.boucle()
    except KeyboardInterrupt:
        from RPi import GPIO
        GPIO.cleanup()
        alarme.affichage.eteindre()
        print("Arrêt propre.")


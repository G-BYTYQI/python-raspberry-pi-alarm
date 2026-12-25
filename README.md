# Raspberry Pi Alarm

A home alarm system running on a Raspberry Pi, written in Python.

## How it behaves

1. The alarm is on and watches the door sensor.
2. When the door opens, the camera records a 5-second video.
3. The user has 30 seconds to press `C` and type the code on the keypad.
4. With the right code, the alarm turns off and the video is deleted.
5. Without it, the buzzer sounds until the code is entered.

The LCD screen shows the status at each step.

## Hardware

| Part | Connection (BCM) |
| --- | --- |
| Door sensor | GPIO 27 |
| Buzzer | GPIO 17 |
| 4x4 keypad | Rows 12, 7, 8, 25 and columns 26, 16, 20, 21 |
| 16x2 LCD screen | I2C, address `0x27` |
| Camera | Raspberry Pi camera |

## Code

Each part has its own class: `capteur.py` (sensor), `clavier.py` (keypad), `affichage.py` (screen), `buzzer.py` and `camera.py`. The logic is in `systeme_alarme.py`.

## Built with

Python · gpiozero · RPi.GPIO · RPLCD · Picamera2

## Run it

```bash
python main.py
```

Before you start, change the example code (`CODE`) in `systeme_alarme.py` and the video folder in `camera.py`.

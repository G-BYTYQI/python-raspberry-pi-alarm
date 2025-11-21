from picamera2 import Picamera2
from picamera2.encoders import H264Encoder
from picamera2.outputs import FfmpegOutput
from time import sleep
from datetime import datetime
import os

class CameraSurveillance:
    def __init__(self, dossier_captures="/home/genis/alarme/captures"):
        """Initialise la caméra et crée le dossier de stockage si nécessaire"""
        self.dossier = dossier_captures
        os.makedirs(self.dossier, exist_ok=True)
        self.cam = Picamera2()

    def enregistrer_video(self, duree=5, prefixe="video"):
        """Enregistre une vidéo MP4 lisible (via FFmpegOutput)"""
        horodatage = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        nom_fichier = f"{prefixe}_{horodatage}.mp4"
        chemin = os.path.join(self.dossier, nom_fichier)

        try:
            print(f"🎥 Enregistrement vidéo stable ({duree}s)...")

            # Configuration vidéo standard et encoder FFmpeg
            config = self.cam.create_video_configuration(main={"size": (1280, 720)})
            self.cam.configure(config)

            encoder = H264Encoder(bitrate=4_000_000)
            sortie = FfmpegOutput(chemin)  # ✅ encapsulation MP4 correcte

            self.cam.start_recording(encoder, output=sortie)
            sleep(duree)
            self.cam.stop_recording()

            print(f"✅ Vidéo enregistrée : {chemin}")
            return chemin

        except Exception as e:
            print(f"❌ Erreur vidéo : {e}")
            return None


import pygame
import os

pygame.mixer.init()

dossier = "musiques"

fichiers = sorted(
    f for f in os.listdir(dossier)
    if f.lower().endswith(".mp3")
)

for fichier in fichiers:
    chemin = os.path.join(dossier, fichier)

    print("Lecture :", fichier)

    pygame.mixer.music.load(chemin)
    pygame.mixer.music.play()

    # Attendre que la musique soit terminée
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

pygame.mixer.quit()

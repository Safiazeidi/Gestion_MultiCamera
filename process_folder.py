import os
import cv2
import csv
from detect_yolo import detect_persons

CAPTURES_DIR = "captures_multi"
CSV_FILE = "results_multicam.csv"

if not os.path.exists(CAPTURES_DIR):
    print(f"Erreur : le dossier '{CAPTURES_DIR}' n'existe pas.")
    exit()

# Création du CSV
with open(CSV_FILE, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["camera", "image_name", "person_count"])

    # Parcourir chaque sous-dossier (chaque caméra)
    for cam_name in os.listdir(CAPTURES_DIR):
        cam_path = os.path.join(CAPTURES_DIR, cam_name)
        if not os.path.isdir(cam_path):
            continue  # ignorer les fichiers qui ne sont pas des dossiers

        images = [f for f in os.listdir(cam_path) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]

        if not images:
            print(f"Aucune image trouvée pour la caméra {cam_name}.")
            continue

        print(f"\nTraitement {len(images)} images pour la caméra {cam_name}...")

        for img_name in images:
            img_path = os.path.join(cam_path, img_name)
            frame = cv2.imread(img_path)

            if frame is None:
                print(f"Impossible de lire {img_name}, ignorée.")
                continue

            # Détection YOLOv8
            person_count, _ = detect_persons(frame)

            writer.writerow([cam_name, img_name, person_count])
            print(f"[{cam_name}] {img_name} --> {person_count} personne(s) détectée(s)")

print("\nTraitement multi-caméras terminé !")
print(f"Résultats stockés dans : {CSV_FILE}")

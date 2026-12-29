import os
import cv2
import csv
from ultralytics import YOLO

# ------------------ Configuration ------------------
CAPTURES_DIR = "captures_multi"
CSV_FILE = "results_multicam.csv"
MODEL_PATH = "yolov8n.pt"  # modèle YOLOv8
CONF_THRESHOLD = 0.5

# Charger le modèle **une seule fois**
model = YOLO(MODEL_PATH)

# ------------------ Détection ------------------
def detect_persons(frame, conf_threshold=CONF_THRESHOLD):
    results = model.predict(frame, verbose=False)  # verbose=False pour ne pas saturer la console
    person_count = 0
    boxes = []

    for r in results:  # normalement, results est une liste d'objets Results
        if r.boxes is None:
            continue
        for box in r.boxes:
            cls = int(box.cls[0])       # classe prédite
            conf = float(box.conf[0])   # confiance
            if cls == 0 and conf >= conf_threshold:  # 0 = personne pour COCO
                person_count += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                boxes.append((x1, y1, x2, y2))
    return person_count, boxes

# ------------------ Traitement ------------------
if not os.path.exists(CAPTURES_DIR):
    print(f"Erreur : le dossier '{CAPTURES_DIR}' n'existe pas.")
    exit()

with open(CSV_FILE, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["camera", "image_name", "person_count"])

    for cam_name in os.listdir(CAPTURES_DIR):
        cam_path = os.path.join(CAPTURES_DIR, cam_name)
        if not os.path.isdir(cam_path):
            continue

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

            person_count, _ = detect_persons(frame)
            writer.writerow([cam_name, img_name, person_count])
            print(f"[Cam {cam_name}] {img_name} --> {person_count} personne(s)")

print("\nTraitement multi-caméras terminé !")
print(f"Résultats stockés dans : {CSV_FILE}")

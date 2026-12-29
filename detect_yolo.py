from ultralytics import YOLO

# Charger le modèle YOLOv8 (modèle léger et rapide)
model = YOLO("yolov8n.pt")   # tu peux mettre yolov8s.pt pour plus de précision

def detect_persons(frame):
    """
    Détecte les personnes dans une image avec YOLOv8.

    Args:
        frame: image OpenCV (numpy array)

    Returns:
        person_count: nombre de personnes détectées
        boxes: liste des bounding boxes [(x1, y1, x2, y2), ...]
    """

    results = model(frame)[0]  # Faire une prédiction

    person_count = 0
    boxes = []

    # Parcourir les objets détectés
    for box in results.boxes:
        cls = int(box.cls.item())        # classe détectée
        conf = float(box.conf.item())    # probabilité

        # Classe 0 = "person" dans COCO
        if cls == 0 and conf > 0.5:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            boxes.append((int(x1), int(y1), int(x2), int(y2)))
            person_count += 1

    return person_count, boxes

import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator  # <--- Import nécessaire

CSV_FILE = "results_multicam.csv"

image_names = []
person_counts = []

with open(CSV_FILE, newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        image_names.append(row["image_name"])
        person_counts.append(int(row["person_count"]))

plt.figure(figsize=(12, 6))
plt.plot(range(len(person_counts)), person_counts, marker='o', color='blue')

plt.title("Nombre de personnes détectées par image")
plt.xlabel("Images")
plt.ylabel("Nombre de personnes")
plt.grid(True)

# --- MODIFICATION ICI ---
# Force l'axe Y à n'utiliser que des entiers
plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))
# ------------------------

# Optionnel : afficher seulement quelques labels d'images pour ne pas saturer l'axe X
plt.xticks(ticks=range(0, len(image_names), max(1, len(image_names)//20)),
           labels=image_names[::max(1, len(image_names)//20)],
           rotation=45, ha="right")

plt.tight_layout()
plt.show()
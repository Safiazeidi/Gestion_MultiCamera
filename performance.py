import psutil
import csv
import time
import os

CSV_FILE = "vm_metrics.csv"

# Création du fichier avec les en-têtes si inexistant
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "CPU_Usage_Percent", "RAM_Usage_Percent", "RAM_Used_GB"])

print("Mesure des performances en cours... (Ctrl+C pour arrêter)")

try:
    while True:
        # Récupération des métriques
        cpu_usage = psutil.cpu_percent(interval=1) # Bloque pendant 1 sec pour mesurer
        ram = psutil.virtual_memory()
        ram_usage_percent = ram.percent
        ram_used_gb = round(ram.used / (1024 ** 3), 2) # Conversion en Go

        # Affichage console
        print(f"CPU: {cpu_usage}% | RAM: {ram_usage_percent}% ({ram_used_gb} GB)")

        # Enregistrement CSV
        with open(CSV_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([time.time(), cpu_usage, ram_usage_percent, ram_used_gb])

except KeyboardInterrupt:
    print("\nMesure arrêtée.")
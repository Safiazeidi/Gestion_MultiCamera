import cv2
import time
import threading
from datetime import datetime
import os

# ---------------------------------------------------------
# LISTE DES CAMÉRAS À CAPTURER
# ---------------------------------------------------------
CAMERA_URLS = [
    "https://hd-auth.skylinewebcams.com/live.m3u8?a=non4ms2eiv9dpsr7nufccaqvq2",
    "https://videos-3.earthcam.com/fecnetwork/45077.flv/media_w1307423601_5417.ts?t=IaBzQqQ9PF2iZeCvMbFTp6ix76s27WFOhowUMND1AQAZJWMIB2FChD5gDLfzJuot&td=202511261153",
    "https://rr3---sn-f5o5-jhok.googlevideo.com/videoplayback?expire=1764198020&ei=IzInaeKhPN7vmLAPxM22mAg&ip=105.71.6.14&id=809RMryNnlM.1&itag=247&aitags=133%2C134%2C135%2C136%2C137%2C160%2C242%2C243%2C244%2C247%2C248%2C271%2C278%2C313&source=yt_live_broadcast&requiressl=yes&xpc=EgVo2aDSNQ%3D%3D&cps=77&met=1764176420%2C&mh=UG&mm=44%2C29&mn=sn-f5o5-jhok%2Csn-h5q7kne6&ms=lva%2Crdu&mv=m&mvi=3&pl=24&rms=lva%2Clva&initcwndbps=531250&siu=1&bui=AdEuB5QrCM0bfqYM5eBq0CF8VpGplmsFuF1-qMQTKV5OsWJB8huAjXfWadpoM45nEMwbl0fogQ&spc=6b0G_ONZcbH7OuVKKsHivT2Rd1tRYYmw1ZTFovp6C8x2YAnuUOJfxUfbcUxu&vprv=1&live=1&hang=1&noclen=1&svpuc=1&mime=video%2Fwebm&ns=X8-oXEJdPxncHHblcY0QpQAQ&rqh=1&gir=yes&mt=1764175949&fvip=1&keepalive=yes&fexp=51552689%2C51565115%2C51565681%2C51580968%2C51669167%2C51673847&c=WEB_EMBEDDED_PLAYER&sefc=1&n=oWwRckMg80c4Qw&sparams=expire%2Cei%2Cip%2Cid%2Caitags%2Csource%2Crequiressl%2Cxpc%2Csiu%2Cbui%2Cspc%2Cvprv%2Clive%2Chang%2Cnoclen%2Csvpuc%2Cmime%2Cns%2Crqh%2Cgir&sig=AJfQdSswRQIgeM-JBSuksT9yFEW6pWjDp5GRk3nklVjz9OP6WDTeikQCIQCLADgXH6hpvIgWcJaGyBukuxf1JosnAeP3aCaGSiLkIA%3D%3D&lsparams=cps%2Cmet%2Cmh%2Cmm%2Cmn%2Cms%2Cmv%2Cmvi%2Cpl%2Crms%2Cinitcwndbps&lsig=APaTxxMwRAIgY9CDQRSh0qIlq_hMwdVMS9FZkTJFKKsUqFfUt1XQBiUCIFYSmkOJ0LGhuLuMe8v-zDpGyHJEtOUGkPNGnfbZwUrK&alr=yes&cpn=5QEdV_i1luLSs_hX&cver=1.20251125.01.00&sq=567803&rn=13&rbuf=20095&pot=MlOJSAbC3Bf31Il0dacZrsPb8pggla_jnvqJV9MgXQylxFMOJgjIr-LqWbL7b91dwAPN_e9uXAeGrFSxwjHTQNBcjxaXI-XoZOGdx9mRbKWfu0e89A==&ump=1&srfvp=1"
]

SAVE_DIR = "captures_multi"

# ---------------------------------------------------------
# Fonction pour capturer chaque caméra
# ---------------------------------------------------------
def capture_camera(camera_url, cam_id):
    cam_folder = os.path.join(SAVE_DIR, f"cam{cam_id}")
    os.makedirs(cam_folder, exist_ok=True)  # créer un dossier par caméra

    cap = cv2.VideoCapture(camera_url)

    if not cap.isOpened():
        print(f"[CAM {cam_id}] Impossible d'ouvrir la caméra.")
        return

    print(f"[CAM {cam_id}] Capture démarrée...")

    while True:
        ret, frame = cap.read()

        if not ret:
            print(f"[CAM {cam_id}] Flux perdu... retry")
            time.sleep(2)
            continue

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{timestamp}.jpg"  # plus besoin du préfixe camX car dossier dédié
        filepath = os.path.join(cam_folder, filename)

        cv2.imwrite(filepath, frame)
        print(f"[CAM {cam_id}] Image capturée : {filename}")

        time.sleep(5)  # capture toutes les 5 secondes

# ---------------------------------------------------------
# Lancer chaque caméra dans un thread
# ---------------------------------------------------------
threads = []

for i, cam_url in enumerate(CAMERA_URLS):
    t = threading.Thread(target=capture_camera, args=(cam_url, i + 1))
    t.daemon = True
    t.start()
    threads.append(t)

print("\n=== Multi-caméras en cours... CTRL+C pour arrêter ===")

# Garder le programme en vie
while True:
    time.sleep(1)


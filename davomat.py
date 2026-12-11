import cv2
import os
from datetime import datetime

papka = os.path.dirname(__file__)

detector = cv2.QRCodeDetector()
kamera = cv2.VideoCapture(0)

kelganlar = set()
oxirgi_ism = "Hozircha hech kim"

while True:
    bor, kadr = kamera.read()

    if not bor:
        print("tasvir yo")
        break

    matn, nuqtalar, _ = detector.detectAndDecode(kadr)

    if matn != "" and matn not in kelganlar:
        kelganlar.add(matn)

        # QR kod ichidagi ism
        oxirgi_ism = matn

        vaqt = datetime.now().strftime("%Y%m%d_%H%M%S")

        with open(os.path.join(papka, "davomat.csv"), "a") as f:
            f.write(matn + "," + vaqt + "\n")

        print(matn, "keldi", vaqt)

    cv2.putText(kadr, "Keldi: " + oxirgi_ism, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.putText(kadr, "Kelganlar: " + str(len(kelganlar)), (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("QR kodli davomat", kadr)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

kamera.release()
cv2.destroyAllWindows()
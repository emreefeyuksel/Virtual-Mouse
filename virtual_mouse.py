import cv2
import numpy as np
import mediapipe as mp
import pyautogui
import time

# --- AYARLAR ---
wCam, hCam = 640, 480  # Kamera çözünürlüğü
frameR = 75  # Çerçeve Daraltma (Frame Reduction) - Elini çok uzatmana gerek kalmasın diye
smoothening = 7  # İmleç titremesini azaltmak için yumuşatma değeri

# PyAutoGUI Güvenlik ayarı (Mouse köşeye gidince hata vermesin)
pyautogui.FAILSAFE = False

# Ekran boyutlarını al
wScr, hScr = pyautogui.size()

# MediaPipe Kurulumu
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Windows için DSHOW
cap.set(3, wCam)
cap.set(4, hCam)

pTime = 0
plocX, plocY = 0, 0  # Önceki lokasyon (Yumuşatma için)
clocX, clocY = 0, 0  # Şimdiki lokasyon

print("Sanal Fare Başlatıldı. Çıkmak için 'q' bas.")

while True:
    # 1. Görüntüyü al
    success, img = cap.read()
    if not success:
        break

    # Görüntüyü aynala (Sağ-Sol karışmaması için önemli)
    img = cv2.flip(img, 1)

    # 2. El tespiti yap
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    # El varsa işlemlere başla
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Landmarkları çiz
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Landmark listesini al (Koordinatlar)
            lmList = []
            for id, lm in enumerate(hand_landmarks.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])

            # Eğer el tespit edildiyse
            if len(lmList) != 0:
                # Parmak uçlarının koordinatları
                x1, y1 = lmList[8][1:]  # İşaret Parmağı (Index)
                x2, y2 = lmList[12][1:]  # Orta Parmak (Middle)

                # --- Hangi Parmaklar Havada? ---
                # Basit bir mantık: Parmak ucu (8), ekleminden (6) daha yukarıdaysa açıktır.
                # (Y koordinatı yukarı çıktıkça azalır, o yüzden < kullanıyoruz)
                fingers = []
                # İşaret parmağı kontrolü
                if lmList[8][2] < lmList[6][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

                # Orta parmak kontrolü
                if lmList[12][2] < lmList[10][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

                # Sınır Kutusu Çiz (Kullanıcının elini hareket ettireceği alan)
                cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

                # --- MOD 1: Sadece İşaret Parmağı Havadaysa -> HAREKET MODU ---
                if fingers[0] == 1 and fingers[1] == 0:
                    # Koordinatları Dönüştür (Kamera -> Ekran Boyutu)
                    # np.interp(değer, [min_giriş, max_giriş], [min_çıkış, max_çıkış])
                    x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                    y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))

                    # Değerleri Yumuşat (Titremeyi engellemek için)
                    clocX = plocX + (x3 - plocX) / smoothening
                    clocY = plocY + (y3 - plocY) / smoothening

                    # Mouse'u hareket ettir
                    pyautogui.moveTo(clocX, clocY)

                    # Görsel geri bildirim (Hareket modunda olduğunu göster)
                    cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)

                    # Şimdiki konumu kaydet
                    plocX, plocY = clocX, clocY

                # --- MOD 2: İşaret ve Orta Parmak Havadaysa -> TIKLAMA MODU ---
                if fingers[0] == 1 and fingers[1] == 1:
                    # İki parmak arasındaki mesafeyi bul
                    length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5  # Pisagor

                    # Tıklama hazırlığı göstergesi (İki parmak ortasında nokta)
                    lineInfo = (x1, y1, x2, y2)
                    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
                    cv2.circle(img, (cx, cy), 15, (0, 255, 0), cv2.FILLED)  # Yeşil renk

                    # Eğer mesafe kısaysa (Parmaklar birleştiyse) -> TIKLA
                    if length < 40:
                        cv2.circle(img, (cx, cy), 15, (0, 255, 0), cv2.FILLED)
                        pyautogui.click()
                        # Çift tıklamayı engellemek için minik bir bekleme eklenebilir ama şart değil.

    # FPS Göster
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int(fps)), (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

    cv2.imshow("AI Virtual Mouse", img)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
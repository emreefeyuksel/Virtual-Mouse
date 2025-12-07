import cv2
import numpy as np
import mediapipe as mp
import pyautogui
import time

#Settings
wCam, hCam = 640, 480  #Cam resolution parameters
frameR = 75  #Frame reduction to reduce hand movement
smoothening = 7  #Smoothening value to reduce mouse vibration

#Failsafe to not to give error when the mouse in the corner
pyautogui.FAILSAFE = False

#Get screen size parameters
wScr, hScr = pyautogui.size()

#Mediapipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  #DSHOW for windows
cap.set(3, wCam)
cap.set(4, hCam)

pTime = 0
plocX, plocY = 0, 0  #Previous location for smoothening process
clocX, clocY = 0, 0  #Location atm

print("Sanal Fare Başlatıldı. Çıkmak için 'q' bas.")

while True:
    success, img = cap.read()
    if not success:
        break

    #Mirroring to prevent confusion
    img = cv2.flip(img, 1)

    #2nd hand detection
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    #If hand exists start the processes
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            #Take landmark list as coordinates
            lmList = []
            for id, lm in enumerate(hand_landmarks.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])

            #If hand detected
            if len(lmList) != 0:
                #Fingertip coordinates
                x1, y1 = lmList[8][1:]  #Index
                x2, y2 = lmList[12][1:]  #Middle

                #which fingers are in the air
                fingers = []
                #Index finger check
                if lmList[8][2] < lmList[6][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

                #Middle finger check
                if lmList[12][2] < lmList[10][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

                #Border box
                cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

                #Mode 1: just index finger so movement mode
                if fingers[0] == 1 and fingers[1] == 0:
                    #Convert coordinates from cam to screen size
                    #np.interp(value, [min_entry, max_entry], [min_exit, max_exit])
                    x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                    y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
                    
                    clocX = plocX + (x3 - plocX) / smoothening #Smoothening to prevent vibration
                    clocY = plocY + (y3 - plocY) / smoothening
                    
                    pyautogui.moveTo(clocX, clocY) #Move the mouse
                    
                    cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED) #Visual feedback
                   
                    plocX, plocY = clocX, clocY #Save current location

                #Mode 2: both fingers so clicking mode
                if fingers[0] == 1 and fingers[1] == 1:
                    #Fınd distance between 2 fingers
                    length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5  #thanks to Pythagoras

                    #Show clicking mode as a point between 2 fingers
                    lineInfo = (x1, y1, x2, y2)
                    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
                    cv2.circle(img, (cx, cy), 15, (0, 255, 0), cv2.FILLED) 

                    #If distance is short than click
                    if length < 40:
                        cv2.circle(img, (cx, cy), 15, (0, 255, 0), cv2.FILLED)
                        pyautogui.click()
                        #I should add a cooldown to prevent double clicking

    #Show fps
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int(fps)), (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

    cv2.imshow("AI Virtual Mouse", img)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()

cv2.destroyAllWindows()

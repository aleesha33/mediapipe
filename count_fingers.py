import mediapipe as mp
import cv2
mphands=mp.solutions.hands
hands=mphands.Hands()

mp_drawing=mp.solutions.drawing_utils

cap=cv2.VideoCapture(0)
while True:
    
    success, img=cap.read()
    imgRGB=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    results=hands.process(imgRGB)
    #print(results)q

    cv2.rectangle(img, (0,0), (150,150), (255,0,255), -1)

    #creating list for tip
    tipIds=[4,8,12,16,20]
    lmlist=[]

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id,lm in enumerate(handLms.landmark):

                cx=lm.x
                cy=lm.y
                lmlist.append([id,cx,cy])
                if len(lmlist)!=0 and len(lmlist)==21:
                    fingers=[]
                #thumb
                    if lmlist[12][1] < lmlist[20][1]:
                        if lmlist[tipIds[0]][1] > lmlist[tipIds[0]-1][1]:
                            fingers.append(0)
                        else:
                            fingers.append(1)
                    else:
                        if lmlist[tipIds[0]][1] < lmlist[tipIds[0]-1][1]:
                            fingers.append(0)
                        else:
                            fingers.append(1)

                #other fingers
                
                    for a in range(1,5):
                        if lmlist[tipIds[a]][2]>lmlist[tipIds[a]-2][2]:
                            fingers.append(0)
                        else:
                            fingers.append(1)
                    print(fingers)

                    if len(fingers) !=0:
                        total = fingers.count(1)
                        print(total)

                    cv2.putText(img, str(total),(50,150),cv2.FONT_HERSHEY_PLAIN,9,(255,0,0),10)    
                 
                mp_drawing.draw_landmarks(img, handLms, mphands.HAND_CONNECTIONS)   


    cv2.imshow("image",img)
    if cv2.waitKey(1)&0xFF==ord("q"):
        break
cap.release()
cv2.destroyAllWindows()



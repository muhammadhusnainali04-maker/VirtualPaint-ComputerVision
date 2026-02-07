import cv2 as cv
import numpy as np


frameWidth=640
frameHeight=480
cap=cv.VideoCapture(0)
cap.set(3,frameWidth)
cap.set(4,frameHeight)
cap.set(10,130)
 
# 0 61 57 179 215 158 red
# 109 21 40 164 229 219 purple
# 86 47 42 144 186 141 blue

myColor=[[0 ,146, 113, 12, 242, 169], # orange
        [49, 51, 19, 81, 193, 174], # green
        [158, 93, 84, 176, 176, 214]] # pink

myColorValues=[[51,153,255],
                [102,204,0],
                [204,153,255]]

# myColor=[[35,82,51,124,204,204],
#         [0,40,168,75,209,234],
#         [70,74,143,179,198,233]]

# myColorValues=[[204,102,0],
#                 [0,0,153],
#                 [178,102,255]] # BGR
myPoint=[]
def Color(img,myColor,myColorValues):
    imgHs=cv.cvtColor(img,cv.COLOR_BGR2HSV)
    count =0
    newPoint=[]
    for color in myColor:
        lower=np.array(color[0:3])
        upper=np.array(color[3:6])
    
        mask=cv.inRange(imgHs,lower,upper)
        x,y=getcounters(mask)
        # cv.circle(imgResult,(x,y),10,(255,0,255),cv.FILLED)
        cv.circle(imgResult,(x,y),10,myColorValues[count],cv.FILLED)
        if x!=0 and y!=0:
            newPoint.append([x,y,count])
        count+=1
        # cv.imshow(str(color[0]),mask)
        # cv.imshow('Mask',mask)
    return newPoint

def getcounters(img):
    counters, hierarchy = cv.findContours(img, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_NONE)
    x,y,w,h=0,0,0,0
    for cnt in counters:
        area = cv.contourArea(cnt)
        if area > 500:
            # cv.drawContours(imgResult, cnt, -1, (255, 0, 0), 3)
            peri = cv.arcLength(cnt, True)
            approx = cv.approxPolyDP(cnt, 0.02 * peri, True)
            x, y, w, h = cv.boundingRect(approx)
    return x+w//2, y


def drawoncanvas(myPoint , myColorVAlues):
    for point in myPoint:
        cv.circle(imgResult,(point[0],point[1]),10,myColorVAlues[point[2]],cv.FILLED)


while True:
    ret, img=cap.read() 
    imgResult=img.copy()
    imgResult = cv.flip(imgResult, 1)
    img = cv.flip(img, 1)
    newPoint=Color(img,myColor,myColorValues)
     
    if len(newPoint)!=0:
        for newP in newPoint:
            myPoint.append(newP)
    if len(myPoint)!=0:
        drawoncanvas(myPoint,myColorValues)
    # cv.imshow('Result',img)
    cv.imshow('Result',imgResult)
    if cv.waitKey(1) & 0xFF==ord('q'):
        break


cap.release()
cv.destroyAllWindows()



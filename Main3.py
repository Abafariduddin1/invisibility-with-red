import cv2
import numpy

video = cv2.VideoCapture(0)
for i in range(60):
    bval,bg = video.read()
flipped = numpy.flip(bg,axis=1)

while True:
    bvalue,framed=video.read()
    flipped2 = numpy.flip(framed,axis=1)
    flippedhsv3 = cv2.cvtColor(flipped2,cv2.COLOR_BGR2HSV)
    lowerred = numpy.array([100,40,40])
    higherred = numpy.array([100,255,255])
    mask1 = cv2.inRange(flippedhsv3,lowerred,higherred)
    lowered2 = numpy.array([155,40,40])
    highered2 = numpy.array([180,255,255])
    mask2 = cv2.inRange(flippedhsv3,lowered2,highered2)
    mask3 = mask1 + mask2
    once=numpy.ones((3,3),dtype=int)
    clean=cv2.morphologyEx(mask3,cv2.MORPH_OPEN,once,iterations=2)
    mask=cv2.dilate(clean,once,iterations=1)
    notmask = cv2.bitwise_not(mask)
    combining = cv2.bitwise_and(flipped,flipped,mask=mask)
    comb2 = cv2.bitwise_and(flipped2,flipped2,mask=notmask)
    final = cv2.addWeighted(combining,1,comb2,1,0)
    cv2.imshow("screen",final)
    cv2.waitKey(0)       
        



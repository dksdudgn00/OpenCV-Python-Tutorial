import cv2
import numpy as np

img = np.zeros((512, 512, 3), np.uint8)
img = cv2.line(img ,(0, 0), (511,511), (255,0,0), 5)

pts = np.array([[10,5], [20,30], [70,20], [50,10]])
pts = pts.reshape((-1,1,2))

img = cv2.rectangle(img, (384,0), (510,128), (0,255,0), 3)
img = cv2.circle(img, (447,63), 63, (0,0,255), -1)
img = cv2.ellipse(img, (256,256), (100,50), 0, 0, 100, 255, -1)

cv2.putText(img, 'OpenCV', (10,500), cv2.FONT_HERSHEY_COMPLEX, 4, (255,255,255), 2)


img = cv2.polylines(img, [pts], True, (0,255,255))
cv2.imshow('img', img)

cv2.waitKey(0)
cv2.destroyAllWindows()
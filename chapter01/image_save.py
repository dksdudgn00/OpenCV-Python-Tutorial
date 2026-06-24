import cv2
from matplotlib import pyplot as plt


img = cv2.imread('lena.jpg', cv2.IMREAD_GRAYSCALE)
cv2.imshow('image', img)
k = cv2.waitKey(0)
if k == 27:
    cv2.destroyAllWindow()
elif k == ord('s'):
    cv2.imwrite('lenagray.png', img)
    cv2.destroyAllWindow()

import cv2 

frame = 'lena.jpg'

original = cv2.imread(frame, cv2.IMREAD_COLOR)
gray = cv2.imread(frame, cv2.IMREAD_GRAYSCALE)
unchange = cv2.imread(frame, cv2.IMREAD_UNCHANGED)

cv2.imshow('Original', original)
cv2.imshow('gray', gray)
cv2.imshow('Unchange', unchange)

cv2.waitKey(0)
cv2.destroyAllWindows()
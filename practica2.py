import cv2
img = cv2.imread("gatita.jpg")
copia = img.copy()
img2 = cv2.cvtColor(copia, cv2.COLOR_BGR2HSV)

H,S,V = cv2.split(img)

cv2.namedWindow("H",cv2.WINDOW_NORMAL) 
cv2.imshow("H", H)
cv2.namedWindow("S",cv2.WINDOW_NORMAL)
cv2.imshow("S", S)
cv2.namedWindow("V",cv2.WINDOW_NORMAL) 
cv2.imshow("V", V)

cv2.imwrite("copia.jpg",copia) 
#cv2.namedWindow("ImagenCopia",cv2.WINDOW_NORMAL) 
cv2.imshow("ImagenCopia", copia)

cv2.waitKey(0)
cv2.destroyAllWindows()
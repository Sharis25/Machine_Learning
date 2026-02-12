import cv2

img = cv2.imread("gatito.jpg")
img2 = img.copy()
img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

cv2.imwrite("Gris.jpg", img2)
img2 = cv2.imread("Gris.jpg")

dosimagenes = cv2.hconcat([img,img2]) 
cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL) 
cv2.imshow("Imagen", dosimagenes)

cv2.waitKey(0)
cv2.destroyAllWindows()
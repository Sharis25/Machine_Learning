import cv2
img = cv2.imread("gatita.jpg")

parte = img[0:,0:250] 
cv2.imwrite("parte.jpg", parte)
parte = cv2.imread("parte.jpg")
cv2.namedWindow("parte", cv2.WINDOW_NORMAL)
cv2.imshow("parte", parte)
print (parte) 

parte2 = img[0:,250:] 
cv2.imwrite("parte2.jpg", parte2)
parte2 = cv2.imread("parte2.jpg")
cv2.namedWindow("parte2", cv2.WINDOW_NORMAL)
cv2.imshow("parte2", parte2)
print (parte2)

alto, ancho,_ = img.shape 
print("pixeles",alto, ancho)

dosimagenes = cv2.hconcat([parte,img,parte2]) 
cv2.namedWindow("ImagenUnidas",cv2.WINDOW_NORMAL) 
cv2.imshow("ImagenUnidas", dosimagenes)

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL) 
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
















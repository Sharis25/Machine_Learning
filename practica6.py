import cv2
img = cv2.imread("globos.jpg")
img1 = cv2.imread("fantasma.jpg")

cv2.imshow("img",img)
cv2.imshow("img1",img1)
alto, ancho,_ = img.shape()
alto1, ancho1,_ = img1.shape()
if(alto+ancho)>(alto1+ancho1):
    img = cv2.resize(img, (ancho1, alto1))
else:
    img1 = cv2.resize(img1, (ancho,alto))
alpha = 0.9 #influencia de la primera imagen
beta = 0.1 #peso de influencia de la segunda imagen
gamma = 0 #valor de compensacion

resultado = cv2.addWeighted(img, alpha, img1, beta, gamma)
cv2.imwrite("resultado.jpg",resultado)
resultado = cv2.imread("resultado.jpg")
cv2.imshow("Resultado",resultado)
cv2.imshow("Imagen",img)
cv2.imshow("Imagen1",img1)
cv2.waitKey(0)
cv2.destroyAllWindows()

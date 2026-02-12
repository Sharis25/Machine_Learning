import cv2
img1 = cv2.imread("marciano.jpg")
img = img1.copy()
roi = cv2.selectROI("ROI",img)
nuevaImagen = img[int(roi[1]):int(roi[1]+roi[3]),int(roi[0]):
                  int(roi[0]+roi[2])]

alto, ancho,_=nuevaImagen.shape
nuevaImagen=cv2.resize(nuevaImagen,(alto,ancho))
cv2.imwrite("recorte.jpg",nuevaImagen)
recorte = cv2.imread("recorte.jpg")
cv2.imshow("Recorte",recorte)
R,G,B = cv2.split(recorte)
while(True):
    if cv2.waitKey(1) & 0xFF == ord('a'):
        print("presiona la letra a")
        cv2.imshow("R", R)
    if cv2.waitKey(1) & 0xFF == ord('s'):
        print("presiona la letra S")
        cv2.imshow("G", G)
    if cv2.waitKey(1) & 0xFF == ord('d'):
        print("presiona la letra D")
        cv2.imshow("B", B)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("salir")
        break
#cv2.nameWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Recorte", recorte)
#cv2.nameWindow("Imagen",cv2.WINDOW_NORMAL)
#cv2.imshow("Imagen",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
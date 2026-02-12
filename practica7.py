#rango de colores 
#verde
#verde claro: 25,20,20
#verde oscuro: 100,255,255
#azul
#azul claro: 100,100,20
#azul oscuro: 125,255,255
#rojo
#rojo claro 1: 0,100,20
#rojo oscuro 1: 5,255,255
#rojo claro 2: 175,100,20
#rojo oscuro 2: 179,255,255
#amarillo
#amarillo claro: 15,100,20
#amarillo oscuro: 45,255,255
#blanco
#blanco claro: 220,220,220
#blanco oscuro:255,255,255


import cv2
import numpy as np
img = cv2.imread("colores.jpg")
cv2.putText(img, "colores a cambiar",
            (50,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255,250,255),
            2)
        

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
azul1 = np.array([100,100,20])
azul2 = np.array([125,255,255])
kernel = np.ones((7,7),np.uint8)

mascara = cv2.inRange(hsv, azul1, azul2)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE,kernel)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN,kernel)

resultado = cv2.bitwise_and(img, img, mask=mascara)
contorno,_ = cv2.findContours(mascara,cv2.RETR_EXTERNAL,
                              cv2.CHAIN_APPROX_SIMPLE)

for i in contorno:
    area = cv2.contourArea(i)
    if area > 500:
        cv2.drawContours(resultado, [i],
                         -1,(255,0,0),3)
        print(area)
        x,y,w,h = cv2.boundingRect(i)
        areas = f"Area: {int(area)}"
        cv2.putText(resultado, areas,
                    (x,y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(255,0,0),2)
        
cv2.imshow("Imagen", img)
cv2.imshow("HSV", hsv)
cv2.imshow("Mascara", mascara)
cv2.imshow("Resultado", resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()
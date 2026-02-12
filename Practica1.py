
import cv2
import easygui as ventana 
from tkinter import messagebox

extension = ["*.jpg","*.png","*.gif"]
imagen = ventana.fileopenbox(msg = "Abrir archivo",
                          title="Buscador de Imagenes",
                          default="",
                          filetypes=extension)
print(imagen[len(imagen)-3:])
ext = imagen[len(imagen)-3:]

if ext in ["jpg","png","gif"]:
    print("Correcto")
    
    img = cv2.imread("gatito")
    alto, ancho,_ = img.shape 
    print(alto, ancho)

    copia = img.copy() 
    copia = cv2.resize(copia,(0,0),fx=0.5, fy=0.5) 
    alto2, ancho2,_=copia.shape
    print(alto2, ancho2)

    cv2.imwrite("copia.jpg",copia) 
    #cv2.namedWindow("ImagenCopia",cv2.WINDOW_NORMAL) #Ajustar la imagen
    cv2.imshow("ImagenCopia", copia)

    #cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL) #Ajustar la imagen
    cv2.imshow("Imagen", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Error")
    messagebox.showinfo("Error", "Imagen Incorrecta")
    


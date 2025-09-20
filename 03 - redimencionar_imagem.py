# redimencionar_imagem.py
import cv2

# Leitura da imagem
img = cv2.imread("./imgs/image01.png")

# Guandando a imagem reduzida
small = cv2.resize(img, None, fx=0.5, fy=0.5)
# Guandando a imagem Aumentada
large = cv2.resize(img, None, fx=2, fy=2)

# Exibindo as imagens
cv2.imshow("Minha imagem Original", img)
cv2.imshow("Minha imagem Reduzida", small)
cv2.imshow("Minha imagem Ampliada", large)

# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()
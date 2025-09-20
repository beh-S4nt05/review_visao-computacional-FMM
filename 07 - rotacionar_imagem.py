# rotacionar_imagem.py
import cv2

img = cv2.imread("../imgs/image01.png")

# Rotação 90º
rotate90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Rotação 45º
(h,w) = img.shape[:2] # Pegando as dimensões da imagem
centro = (w//2, h//2) # Pegando o centro
matriz = cv2.getRotationMatrix2D(centro, 45, 1.0) # Criando a matriz
rotate45 = cv2.warpAffine(img, matriz, (w, h)) # Aplicando a rotação

# Exibindo as imagens
cv2.imshow("Original", img)
cv2.imshow("Rotação 90", rotate90)
cv2.imshow("Rotação 45", rotate45)

# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()

# trabalhando_pixels_transformations.py
import cv2

# Leitura da imagem
img = cv2.imread("./imgs/BelaFotoItalia.png")
# Aplicando o negativo
negativo = 255 - img

# Exibindo as imagens
cv2.imshow("Original", img)
cv2.imshow("Negativo", negativo)

# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()

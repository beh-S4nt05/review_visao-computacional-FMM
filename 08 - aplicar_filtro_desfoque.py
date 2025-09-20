# aplicar_filtro_desfoque.py
import cv2

# Leitura da imagem
img = cv2.imread("./imgs/BelaFotoItalia.png")

# Aplicando os filtros
gauss = cv2.GaussianBlur(img, (7, 7), 0) # Desfoque gaussiano
median = cv2.medianBlur(img, 7) # Desfoque com média

# Exibindo as imagens
cv2.imshow("Original", img) 
cv2.imshow("Gaussian", gauss)
cv2.imshow("Median", median)

# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()

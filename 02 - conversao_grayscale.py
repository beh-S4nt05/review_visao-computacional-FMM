# conversao_grayscale.py
import cv2

# Leitura da imagem
img = cv2.imread("./imgs/PonteLindaBeiraMar.png")
# Guardando a imagem preto e branco
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Exibindo as imagens
cv2.imshow("Minha imagem Colorida", img)
cv2.imshow("Minha imagem Preto no Branco", gray)

# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()
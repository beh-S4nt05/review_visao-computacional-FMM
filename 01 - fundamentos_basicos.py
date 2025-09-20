# fundamentos_basicos.py
import cv2

# Carregar imagem 
img = cv2.imread("./imgs/PonteLindaBeiraMar.jpg")

# Exibir imagem em uma janela
cv2.imshow("Minha imagem", img)

# Esperar até pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()
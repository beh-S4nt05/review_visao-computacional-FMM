# recortar_regiao_interesse - ROI.py
import cv2

# Leitura da imagem
img = cv2.imread("./imgs/PonteLindaBeiraMar.png")

# Selecionar região (y1:y2), (x1:x2)
roi = img[300:506, 300:490]

# Exibir as imagens
cv2.imshow("Original", img)
cv2.imshow("Recorte de Interesse", roi)

# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()
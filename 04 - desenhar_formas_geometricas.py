# desenhar_formas_geometricas.py
import cv2
import numpy as np

# Criar uma imagem em branco de tamanho (500x500)px, 3 canais de cor
img = np.zeros((500, 500, 3), np.uint8)

# Desenhos de Figuras Geométricas
# figuras (img= "local onde vai ser colocado a imagem", x1, y1), (x2, y2), cor, espessura da linha)
cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), -1) # Retangulo Verde
cv2.circle(img, (300,300), 50, (255,0,0), -1) # Circulo Azul
cv2.line(img, (0,0), (500,500), (0,0,255), 5) # Linha Vermelha

cv2.putText(img, "Breno Santos", (160,250), # Parte um 
cv2.FONT_HERSHEY_SIMPLEX, 1, (200,200,200), 2) # Parte dois

# Exibir a imagem
cv2.imshow("Meu desenho", img)
# Esperar ate pressionar uma tecla
cv2.waitKey(0)
# Destruir as janelas abertas
cv2.destroyAllWindows()
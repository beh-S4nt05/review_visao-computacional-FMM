# desenhando_com_mouse.py
import cv2
import numpy as np

# Criar imagem em branco
img = np.zeros((500, 500, 3), dtype="uint8")

# Função para desenhar
def desenhar(event, x, y, flags, param):
    # Verifica se o botão esquerdo foi pressionado
    if event == cv2.EVENT_LBUTTONDOWN:
        # Desenha um circulo vermelho na posição do ponteiro do mouse
        cv2.circle(img, (x, y), 20, (0, 255, 0), -1)

# Cria a janela
cv2.namedWindow("Desenho")
# Registra a função
cv2.setMouseCallback("Desenho", desenhar)

while True:
    # Exibe a imagem
    cv2.imshow("Desenho", img)
    # Verifica se a tecla "q" foi pressionada
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break  # Para o loop

# Destroi as janelas abertas
cv2.destroyAllWindows()

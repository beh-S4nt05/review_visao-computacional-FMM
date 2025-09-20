# conversao_em_tempo_real.py
import cv2
import numpy as np

# Captura de uma Câmera
cap = cv2.VideoCapture(0)

while True:
    # Leitura do Frame/ Vídeo a partir da Câmera
    ret, frame = cap.read()
    # Verifica se o Frame foi capturado
    if not ret:
        break # Para o loop

    # Converte para cinza
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Converte para cinza
    gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # duas imagens lado a lado
    lado_a_lado = np.hstack((frame, gray_bgr))

    # Exibe o Frame
    cv2.imshow("Colorido e Cinza", lado_a_lado)

    # Verifica se a tecla "q" foi pressionada
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break  # Para o loop

# Libera a Câmera
cap.release()
# Destroi as janelas abertas
cv2.destroyAllWindows()

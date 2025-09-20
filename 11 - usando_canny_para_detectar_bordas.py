# usando_canny_para_detectar_bordas.py
import cv2

# Captura de uma Câmera
cap = cv2.VideoCapture(0)

while True:
    # Leitura do Frame/ Vídeo a partir da Câmera
    ret, frame = cap.read()
    # Verifica se o Frame foi capturado
    if not ret:
        break  # Para o loop

    # Aplica o Canny
    bordas = cv2.Canny(frame, 100, 200)

    # Exibe o Frame
    cv2.imshow("Bordas", bordas)

    # Verifica se a tecla "q" foi pressionada
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break  # Para o loop

# Libera a Câmera
cap.release()
# Destroi as janelas abertas
cv2.destroyAllWindows()

import cv2

# Carrega a imagem do disco
# Certifique-se de que 'imagem.png' está no mesmo diretório ou forneça o caminho completo
img = cv2.imread("imagem.png")

# Verifica se a imagem foi carregada corretamente
if img is None:
    print("Erro: Não foi possível carregar a imagem. Verifique o caminho do ficheiro.")
else:
    # Aplica um desfoque Gaussiano à imagem
    # O segundo argumento é o tamanho do kernel (largura, altura) - deve ser ímpar
    # O terceiro argumento é o desvio padrão nos eixos X e Y (0 significa calculado automaticamente)
    blur = cv2.GaussianBlur(img, (15, 15), 0)

    # Exibe a imagem desfocada
    cv2.imshow("Blur", blur)

    # Espera indefinidamente por uma tecla ser pressionada
    cv2.waitKey(0)

    # Destrói todas as janelas criadas pelo OpenCV
    cv2.destroyAllWindows()

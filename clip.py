from collections import deque
from datetime import datetime
import os
import time
import cv2
from gpiozero import Button

# Parâmetros de captura e buffer circular
PINO_BOTAO = 17
TEMPO_BUFFER = 30
FPS = 20
MAX_FRAMES = TEMPO_BUFFER * FPS

# Diretório de saída no pendrive
CAMINHO_PENDRIVE = "/media/epirasp/usb_pendrive/gols/"

if not os.path.exists(CAMINHO_PENDRIVE):
    try:
        os.makedirs(CAMINHO_PENDRIVE)
    except Exception as e:
        print(
            f"[!] Falha ao acessar o pendrive ({e}); salvando em /home/epirasp/Desktop/clipol/."
        )
        CAMINHO_PENDRIVE = "/home/epirasp/Desktop/clipol/"

buffer = deque(maxlen=MAX_FRAMES)
gravando = False


def salvar_video():
    """Exporta os frames armazenados no buffer circular para arquivo MP4."""
    global gravando

    if gravando:
        print("\n[!] Gravação em andamento; novo acionamento ignorado.")
        return

    gravando = True
    print("\n[⚽] Acionamento registrado; exportando clipe...")

    frames_para_salvar = list(buffer)

    if len(frames_para_salvar) == 0:
        print("[!] Buffer vazio; nenhum vídeo salvo.")
        gravando = False
        return

    altura, largura, _ = frames_para_salvar[0].shape
    nome_arquivo = datetime.now().strftime("gol_%Y-%m-%d_%H-%M-%S.mp4")
    caminho_completo = os.path.join(CAMINHO_PENDRIVE, nome_arquivo)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(caminho_completo, fourcc, FPS, (largura, altura))

    for frame in frames_para_salvar:
        out.write(frame)

    out.release()
    print(f"[✔] Clipe salvo em: {caminho_completo}")
    gravando = False


def iniciar_camera():
    """Mantém a captura contínua e alimenta o buffer circular em memória."""
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, FPS)

    print(f"🎥 Captura iniciada | Destino: {CAMINHO_PENDRIVE}")
    print(
        f"⏳ Aguarde {TEMPO_BUFFER}s para preenchimento completo do buffer."
    )
    print("🛑 Pressione CTRL + C para encerrar.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                time.sleep(1)
                continue
            buffer.append(frame)

    except KeyboardInterrupt:
        print("\n[!] Encerrando execução...")
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    botao = Button(PINO_BOTAO, bounce_time=0.1)
    botao.when_pressed = salvar_video
    iniciar_camera()

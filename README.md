# Clipol (Gol Cam - Raspberry Pi 4)

Sistema embarcado para gravação retroativa de lances esportivos baseado em buffer circular em memória RAM e acionamento físico via GPIO.

## Arquitetura Atual (MVP de Bancada)
* **Processamento:** Raspberry Pi 4 (4GB RAM) em modo *headless*
* **Captura:** Webcam USB (640x480 @ 20 FPS) via OpenCV
* **Buffer:** Fila circular (`collections.deque`) mantendo os últimos 30 segundos (600 frames) em RAM
* **Armazenamento:** Exportação direta em `.mp4` para pendrive USB 3.0 (`/media/epirasp/usb_pendrive/gols/`)
* **Gatilho:** Botão THT em protoboard com *debounce* por software (`0.1s`)

## Pinagem (Raspberry Pi 4)
| Componente | Função | Pino Físico | BCM |
| :--- | :--- | :---: | :---: |
| Botão (Terminal 1) | Sinal de disparo (*Pull-up* interno) | 11 | GPIO 17 |
| Botão (Terminal 2) | Referência | 9 | GND |

## Execução na Raspberry Pi
```bash
cd /home/epirasp/Desktop/clipol
source venv/bin/activate
pip install -r requirements.txt
python clip.py

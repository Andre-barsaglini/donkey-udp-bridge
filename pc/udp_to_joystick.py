#!/usr/bin/env python3
import socket
import json
import uinput
import time

UDP_IP = "0.0.0.0"
UDP_PORT = 9092

def map_value(val, in_min=-1.0, in_max=1.0, out_min=0, out_max=255):
    """Mapeia um valor de entrada para a faixa de saída."""
    return int((val - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

def main():
    # Cria dispositivo de joystick virtual com dois eixos
    events = (
        uinput.ABS_X + (0, 255, 0, 0),  # steering
        uinput.ABS_Y + (0, 255, 0, 0),  # throttle
    )
    with uinput.Device(events, name="Donkey UDP Joystick", vendor=0x1234, product=0x5678) as device:
        print(f"Joystick virtual criado. Aguardando UDP na porta {UDP_PORT}...")

        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind((UDP_IP, UDP_PORT))
        sock.settimeout(0.1)  # timeout para permitir KeyboardInterrupt

        while True:
            try:
                data, addr = sock.recvfrom(1024)
                cmd = json.loads(data.decode())
                angle = float(cmd.get('angle', 0.0))
                throttle = float(cmd.get('throttle', 0.0))

                x = map_value(angle)
                y = map_value(throttle)

                device.emit(uinput.ABS_X, x)
                device.emit(uinput.ABS_Y, y)

            except socket.timeout:
                continue
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Erro: {e}")

if __name__ == "__main__":
    main()
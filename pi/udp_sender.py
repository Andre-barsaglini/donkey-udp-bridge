# udp_sender.py
import socket
import json
import time

class UDPCommandSender:
    """
    Donkey Car part that forwards angle and throttle commands to a remote host via UDP.
    """
    def __init__(self, ip, port, interval=0.02):
        """
        Args:
            ip (str): IP address of the target machine (PC).
            port (int): UDP port.
            interval (float): Minimum time between sends in seconds.
        """
        self.ip = ip
        self.port = port
        self.interval = interval
        self.last_sent = 0
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def run(self, angle, throttle):
        """
        Called on each vehicle loop iteration.
        """
        now = time.time()
        if now - self.last_sent >= self.interval:
            try:
                msg = json.dumps({
                    'angle': float(angle),
                    'throttle': float(throttle),
                    'timestamp': now
                })
                self.sock.sendto(msg.encode(), (self.ip, self.port))
                self.last_sent = now
            except Exception as e:
                print(f"UDP send error: {e}")
        return angle, throttle

    def shutdown(self):
        self.sock.close()
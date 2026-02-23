# donkey-udp-bridge
Part criada para sincronização dos controles do donkey car físico com o donkey sim


No seu arquivo manage.py do Raspberry Pi, adicione:

```
from udp_sender import UDPCommandSender

# ... após a criação do veículo (V) e antes de iniciar ...

udp_sender = UDPCommandSender(ip='192.168.1.100', port=9092)  # IP fixo do PC
V.add(udp_sender, inputs=['angle', 'throttle'], outputs=['angle', 'throttle'])
```
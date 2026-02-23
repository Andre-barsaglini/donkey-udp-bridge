# donkey-udp-bridge
Part criada para sincronização dos controles do donkey car físico com o donkey sim


## No Raspberry pi:

Copie o conteúdo da pasta `pi` para a pasta `~/mycar/parts/` (se não existir, crie uma pasta parts).

Modifique o arquivo manage.py do Raspberry Pi:

Nos imports, inclua mais um:

```
from parts.udp_sender import UDPCommandSender
```

Em qualquer lugar entre as linhas `outputs=['steering', 'throttle'])` e `add_drivetrain(V, cfg)` . Configure o valor do IP do PC e certifique-se que a porta nao esta sendo bloqueada por firewall.
```
udp_sender = UDPCommandSender(ip='192.168.1.100', port=9092)  # IP fixo do PC
V.add(udp_sender, inputs=['angle', 'throttle'], outputs=['angle', 'throttle'])
```

## No PC:

A parte que roda no PC não esta integrada como part, entao nao precisa alterar nada alem da inclusao do modulo de joystick personalizado.

Instale as dependências:

```
pip install python-uinput
```

É importante verificar as permissões de acesso do uinput, para testar, é suficiente `sudo chmod 666 /dev/uinput` antes de rodar o script.

No arquivo `myconfig.py` do carro instalado no PC, remova os comentários e altere os valores dos itens:

```
USE_JOYSTICK_AS_DEFAULT = True
CONTROLLER_TYPE = "custom"
JOYSTICK_DEVICE_FILE = "/dev/input/js0"  # ou js1, verifique com 'ls /dev/input/js*'
```

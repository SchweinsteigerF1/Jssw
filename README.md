<div align="center">

# Jssw

### Just a Simple System Watcher

Um painel rápido e elegante no terminal para visualizar informações do seu sistema Linux.

![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white)
![Rich](https://img.shields.io/badge/Rich-Terminal_UI-4B8BBE)
![Linux](https://img.shields.io/badge/Linux-Arch%20friendly-FCC624?logo=linux&logoColor=black)
![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-green)

</div>

## Sobre

**Jssw** mostra, em poucos segundos, dados do sistema, hardware, rede e energia diretamente no terminal.

O projeto está na versão **0.1.0** e foi desenvolvido em Python com a biblioteca [Rich](https://github.com/Textualize/rich) para uma saída colorida e organizada.

## Informações exibidas

| Categoria | Dados |
| --- | --- |
| Sistema | Distribuição, hostname, kernel, uptime, pacotes, shell e diretório atual |
| Hardware | Modelo, CPU, uso e temperatura, GPU, memória RAM e armazenamento |
| Dispositivos | Brilho da tela e volume de áudio |
| Rede e energia | Rede Wi-Fi, endereço IP local e estado da bateria |

## Pré-requisitos

- Linux
- Python 3
- Biblioteca Python `rich`
- Utilitários encontrados em sistemas baseados em Arch Linux:
  - `pacman`
  - `lscpu`
  - `lspci`
  - `free`
  - `df`
  - `top`
  - `ip`
  - `nmcli`
  - `wpctl`

Algumas informações podem aparecer como `N/A`, `Offline` ou `Desktop / Sem bateria` quando o hardware ou utilitário correspondente não estiver disponível.

## Instalação
### Em breve ele estara no AUR

```bash
git clone https://github.com/SchweinsteigerF1/Jssw.git
cd Jssw

python -m venv jssw/.venv
source jssw/.venv/bin/activate
python -m pip install rich

# Na mesma pasta do jssw.py rode
chmod +x ./jssw.py
./jssw.py
```

## Uso

```bash
python jssw/jssw.py
```

Saída esperada:

```text
Just a Simple System Watcher • v0.1.0
Copyright Schweinsteiger Pacheco Dias. All Rights Reserved.

Sistema
  OS: Nome da distribuição
  Hostname: Nome do computador
  Kernel: Versão do kernel
  Uptime: Tempo ligado
  Pacotes: Quantidade (pacman)

Hardware
  Modelo: Modelo do computador
  CPU: Processador
  Uso de CPU: Porcentagem
  Temperatura: Temperatura atual
  GPU: Placa de vídeo
  RAM: Uso / total

Rede & Energia
  Wi-Fi: Rede conectada
  IP: Endereço IPv4 local
  Bateria: Porcentagem e estado
```

## Estrutura do projeto

```text
Jssw/
├── jssw/
│   └── jssw.py
├── LICENSE
├── README.md
└── .gitignore
```
[![Architecture diagram](https://gitdiagram.com/diagram-badge.svg)](https://gitdiagram.com/schweinsteigerf1/jssw?utm_source=readme&utm_medium=badge)

## Licença

Distribuído sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais informações.

---

#### SchweinsteigerF

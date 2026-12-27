<div align="center">

<img src="assets/logotipo.png" alt="Logotipo do Jssw" width="180">

# Jssw

### Just a Simple System Watcher
Site: https://schweinsteigerf1.github.io/Jssw/

Um painel rápido e elegante no terminal para visualizar informações do seu sistema Linux.

![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white)
![Rich](https://img.shields.io/badge/Rich-Terminal_UI-4B8BBE)
![Linux](https://img.shields.io/badge/Linux-Arch%20friendly-FCC624?logo=linux&logoColor=black)
![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-green)

</div>

## Sobre

**Jssw** mostra, em poucos segundos, dados do sistema, hardware, rede e energia diretamente no terminal.

O projeto está na versão **0.1.0** e foi desenvolvido em Python com a biblioteca [Rich](https://github.com/Textualize/rich) para uma saída colorida e organizada.

<div align="center">

<img src="assets/jssw.png" alt="Tela do Jssw no terminal" width="760">

</div>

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

### Em breve no AUR

```bash
git clone https://github.com/SchweinsteigerF1/Jssw.git
cd Jssw

python -m venv jssw/.venv
source jssw/.venv/bin/activate
python -m pip install rich

chmod +x ./jssw/jssw.py
./jssw/jssw.py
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
  Shell: Shell atual
  Diretório: Diretório atual

Desktop
  DE: Ambiente gráfico
  WM: Gerenciador de janelas
  Tema: Tema GTK ou KDE
  Ícones: Pacote de ícones
  Fonte: Fonte configurada

Hardware
  Modelo: Modelo do computador
  CPU: Processador
  Uso de CPU: Porcentagem
  Temperatura: Temperatura atual
  GPU: Placa de vídeo
  RAM: Uso / total
  Armazenamento: Uso / total
  Brilho: Porcentagem
  Volume: Porcentagem

Rede & Energia
  Wi-Fi: Rede conectada
  IP: Endereço IPv4 local
  Bateria: Porcentagem e estado
```

## Como funciona

O Jssw consulta arquivos e utilitários do Linux, organiza os dados coletados e os apresenta no terminal com suporte de cores fornecido pela biblioteca Rich.

<div align="center">

<img src="assets/SchweinsteigerF1-Jssw-diagram.png" alt="Diagrama da arquitetura do Jssw" width="850">

</div>

## Estrutura do projeto

```text
Jssw/
├── jssw/
│   └── jssw.py
├── assets/
│   ├── jssw.png
│   ├── logotipo.png
│   └── SchweinsteigerF1-Jssw-diagram.png
├── LICENSE
├── README.md
└── .gitignore
```

## Licença

Distribuído sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais informações.

---

#### SchweinsteigerF

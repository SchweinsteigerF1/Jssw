#!/usr/bin/env python3
import subprocess
import os
import configparser
import re
import shutil
from rich.console import Console

C = Console()

env = os.environ.copy()
env["LC_ALL"] = "C"
env["LANG"] = "C"

def executar(comando):
    try:
        return subprocess.run(
            comando,
            capture_output=True,
            text=True,
            env=env,
        )
    except (FileNotFoundError, PermissionError):
        return None

def saida(comando):
    resultado = executar(comando)
    if resultado is None:
        return ""
    return resultado.stdout.strip()

C.print("[bold cyan]Just a Simple System Watcher[/bold cyan] [dim]•[/dim] [bold green]v0.1.0[/bold green]")
C.print("[dim]Copyright Schweinsteiger Pacheco Dias. All Rights Reserved.[/dim]\n")

# 1. Comandos diretos (respondem em 1 linha só)
modelo = saida(["cat", "/sys/devices/virtual/dmi/id/product_name"]) or "Desconhecido"
kernel = saida(["uname", "-r"]) or "Desconhecido"

# 2. Comandos que respondem um textão (precisam de 'for' para achar a linha)
cpu = "Desconhecido"
cpu_texto = saida(["lscpu"])
for linha in cpu_texto.splitlines():
    if ":" in linha and linha.split(":", 1)[0].strip().lower() in ("model name", "nome do modelo"):
        cpu = linha.split(":", 1)[1].strip()
        break

gpu = "Desconhecido"
gpu_texto = saida(["lspci"])
for linha in gpu_texto.splitlines():
    if "VGA" in linha:
        gpu = linha.split(": ", 1)[1].strip() if ": " in linha else "Desconhecido"
        break

ram = "Desconhecido"
ram_texto = saida(["free", "-h"])
for linha in ram_texto.splitlines():
    if "Mem" in linha:
        partes = linha.split()
        if len(partes) >= 3:
            ram = partes[2] + " / " + partes[1]
        break

os_texto = saida(["cat", "/etc/os-release"])
system = "Desconhecido"

for linha in os_texto.splitlines():
    if linha.startswith("PRETTY_NAME="):
        system = linha.split("=", 1)[1].strip('"')
        break

host = saida(["uname", "-n"]) or "Desconhecido"

disk = "Desconhecido"
disk_texto = saida(["df", "-h", "/"])
linhas_disk = disk_texto.splitlines()
if len(linhas_disk) >= 2:
    partes_disk = linhas_disk[1].split()
    if len(partes_disk) >= 5:
        disk = partes_disk[2] + " / " + partes_disk[1] + f" ({partes_disk[4]})"

uptime = saida(["uptime", "-p"]) or "Desconhecido"

shell = os.path.basename(os.environ.get("SHELL", ""))

diretorio = os.getcwd().replace(os.path.expanduser("~"), "~")

bat_pasta = "/sys/class/power_supply/BAT1" if os.path.exists("/sys/class/power_supply/BAT1") else "/sys/class/power_supply/BAT0"

if os.path.exists(bat_pasta):
    porcentagem = saida(["cat", f"{bat_pasta}/capacity"])
    status = saida(["cat", f"{bat_pasta}/status"])
    if porcentagem.isdigit():
        bateria = f"{porcentagem}% ({status or 'Estado desconhecido'})"
    else:
        bateria = "Estado da bateria indisponível"
else:
    bateria = "Desktop / Sem bateria"

pacotes = "Desconhecido"
for comando, nome in (
    (["pacman", "-Qq"], "pacman"),
    (["dpkg-query", "-W"], "dpkg"),
    (["rpm", "-qa"], "rpm"),
    (["apk", "info"], "apk"),
):
    if shutil.which(comando[0]):
        pacotes_texto = saida(comando)
        if pacotes_texto:
            pacotes = f"{len(pacotes_texto.splitlines())} ({nome})"
        break

ip_texto = saida(["ip", "-4", "-o", "addr", "show", "scope", "global"])
partes_ip = ip_texto.split()
ip_local = partes_ip[3].split("/")[0] if len(partes_ip) >= 4 else "Offline"

temp_raw = saida(["cat", "/sys/class/thermal/thermal_zone0/temp"])
temp = f"{int(temp_raw) / 1000:.1f}°C" if temp_raw.isdigit() else "N/A"

wifi_res = saida(["nmcli", "-t", "-f", "ACTIVE,SSID", "dev", "wifi"])
wifi = "Desconectado"
for linha in wifi_res.splitlines():
    if linha.startswith("yes:") or linha.startswith("sim:"):
        wifi = linha.split(":", 1)[1]
        break

brilho = "N/A"
pasta_backlight = "/sys/class/backlight"
if os.path.exists(pasta_backlight) and os.listdir(pasta_backlight):
    tela = os.listdir(pasta_backlight)[0]
    atual_texto = saida(["cat", f"{pasta_backlight}/{tela}/brightness"])
    maximo_texto = saida(["cat", f"{pasta_backlight}/{tela}/max_brightness"])
    if atual_texto.isdigit() and maximo_texto.isdigit():
        atual = int(atual_texto)
        maximo = int(maximo_texto)
        if maximo > 0:
            brilho = f"{round((atual / maximo) * 100)}%"

vol_texto = saida(["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"])
if "MUTED" in vol_texto:
    volume = "Mudo"
elif "Volume:" in vol_texto:
    valor = float(vol_texto.split()[1])
    volume = f"{round(valor * 100)}%"
else:
    volume = "N/A"

cpu_uso = "N/A"
top_texto = saida(["top", "-bn1"])
for linha in top_texto.splitlines():
    if "cpu(" in linha.lower().replace("%", ""):
        idle = re.search(r"([0-9]+(?:[.,][0-9]+)?)\s*id", linha, re.IGNORECASE)
        if idle:
            ocioso = float(idle.group(1).replace(",", "."))
            cpu_uso = f"{100 - ocioso:.1f}%"
        break

sessao = os.environ.get("XDG_SESSION_TYPE", "").capitalize()

de = os.environ.get("XDG_CURRENT_DESKTOP") or os.environ.get("DESKTOP_SESSION") or "Nenhum / TTY"
if ":" in de:
    de = de.split(":")[-1]

wms_conhecidos = [
    "hyprland", "sway", "i3", "bspwm", "dwm", "awesome", "openbox", "fluxbox",
    "qtile", "xmonad", "herbstluftwm", "wayfire", "river", "labwc", "niri",
    "mutter", "kwin_wayland", "kwin_x11", "xfwm4", "marco", "cinnamon", "budgie-wm"
]

processos = saida(["ps", "-e", "-o", "comm="]).splitlines()
wm = "Desconhecido"

for p in processos:
    if p.lower() in wms_conhecidos:
        wm = p
        break

if wm.startswith("kwin"):
    wm = "KWin"

def ler_gsettings(chave):
    res = executar(["gsettings", "get", "org.gnome.desktop.interface", chave])
    if res is not None and res.returncode == 0 and res.stdout.strip():
        return res.stdout.strip().strip("'")
    return None

tema = None
icones = None
fonte = None

if "KDE" in de.upper():
    kdeglobals = os.path.expanduser("~/.config/kdeglobals")
    if os.path.exists(kdeglobals):
        cfg = configparser.ConfigParser(strict=False)
        cfg.read(kdeglobals)
        if "Icons" in cfg:
            icones = cfg["Icons"].get("Theme")
        if "General" in cfg:
            tema = cfg["General"].get("ColorScheme")
            fonte = cfg["General"].get("font")
            if fonte:
                partes_fonte = fonte.split(",")
                if len(partes_fonte) >= 2:
                    fonte = f"{partes_fonte[0]} {partes_fonte[1]}"

if not tema:
    tema = ler_gsettings("gtk-theme")
if not icones:
    icones = ler_gsettings("icon-theme")
if not fonte:
    fonte = ler_gsettings("font-name")

if not tema or not icones or not fonte:
    gtk3_ini = os.path.expanduser("~/.config/gtk-3.0/settings.ini")
    if os.path.exists(gtk3_ini):
        cfg = configparser.ConfigParser()
        cfg.read(gtk3_ini)
        if "Settings" in cfg:
            tema = tema or cfg["Settings"].get("gtk-theme-name")
            icones = icones or cfg["Settings"].get("gtk-icon-theme-name")
            fonte = fonte or cfg["Settings"].get("gtk-font-name")

tema = tema or "Desconhecido"
icones = icones or "Desconhecido"
fonte = fonte or "Desconhecido"


# --- SISTEMA & SESSÃO ---
C.print("[bold yellow]Sistema[/bold yellow]")
C.print("[bold cyan]  OS: [/bold cyan]" + system)
C.print("[bold cyan]  Hostname: [/bold cyan]" + host)
C.print("[bold cyan]  Kernel: [/bold cyan]" + kernel)
C.print("[bold cyan]  Uptime: [/bold cyan]" + uptime)
C.print("[bold cyan]  Pacotes: [/bold cyan]" + pacotes)
C.print("[bold cyan]  Shell: [/bold cyan]" + shell)
C.print("[bold cyan]  Diretório: [/bold cyan]" + diretorio + "\n")

# --- DESKTOP ---
C.print("[bold yellow]Desktop[/bold yellow]")
C.print("[bold cyan]  DE: [/bold cyan]" + de)
C.print("[bold cyan]  WM: [/bold cyan]" + (f"{wm} ({sessao})" if sessao else wm))
C.print("[bold cyan]  Tema: [/bold cyan]" + tema)
C.print("[bold cyan]  Ícones: [/bold cyan]" + icones)
C.print("[bold cyan]  Fonte: [/bold cyan]" + fonte + "\n")

# --- HARDWARE ---
C.print("[bold yellow]Hardware[/bold yellow]")
C.print("[bold cyan]  Modelo: [/bold cyan]" + modelo)
C.print("[bold cyan]  CPU: [/bold cyan]" + cpu)
C.print("[bold cyan]  Uso de CPU: [/bold cyan]" + cpu_uso)
C.print("[bold cyan]  Temperatura: [/bold cyan]" + temp)
C.print("[bold cyan]  GPU: [/bold cyan]" + gpu)
C.print("[bold cyan]  RAM: [/bold cyan]" + ram)
C.print("[bold cyan]  Armazenamento: [/bold cyan]" + disk)
C.print("[bold cyan]  Brilho: [/bold cyan]" + brilho)
C.print("[bold cyan]  Volume: [/bold cyan]" + volume + "\n")

# --- REDE & ENERGIA ---
C.print("[bold yellow]Rede & Energia[/bold yellow]")
C.print("[bold cyan]  Wi-Fi: [/bold cyan]" + wifi)
C.print("[bold cyan]  IP: [/bold cyan]" + ip_local)
C.print("[bold cyan]  Bateria: [/bold cyan]" + bateria)

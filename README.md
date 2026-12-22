# Biblioteca Offline

Aplicativo desktop para Windows que transforma **playlists, álbuns e faixas públicas do Spotify** em uma biblioteca local de arquivos **MP3** organizados, com **tags ID3v2.3** e **capa do álbum** — pronto para usar no **pendrive**, **som automotivo** ou qualquer player offline.

![Versão](https://img.shields.io/badge/vers%C3%A3o-v2.0.4-d4af37)
![Plataforma](https://img.shields.io/badge/plataforma-Windows-0078D6)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![Release](https://img.shields.io/github/v/release/edilsoncharneski-prog/biblioteca-offline?color=39d98a&label=download)

**[⬇️ Baixar a última versão (Instalador Windows)](https://github.com/edilsoncharneski-prog/biblioteca-offline/releases/latest)**

![Biblioteca Offline em execução](docs/screenshot.png)

---

## Por que criei isso?

Ferramenta criada para uso pessoal e educacional, pensada para quem mora em locais com pouca internet móvel e ainda usa pendrive no dia a dia.

Em vez de obrigar o usuário a instalar Python, FFmpeg, Deno e ficar digitando comandos no terminal, o **Biblioteca Offline** empacota tudo em um instalador Windows simples: basta colar o link do Spotify e clicar em **Iniciar Download**.

---

## Recursos

- **Interface gráfica moderna** em `customtkinter` (tema escuro).
- **Zero configuração:** instalador já inclui `yt-dlp`, `FFmpeg`, `FFprobe` e `Deno`.
- **Metadados completos (ID3v2.3):** título, artista, álbum, número da faixa, disco e capa em JPEG/PNG (compatível com som automotivo e pendrives).
- **Nomes de arquivo padronizados:** `Artista - Titulo.mp3`, pulando automaticamente músicas já baixadas ao retomar uma playlist.
- **Filtro inteligente no YouTube:** pontua os melhores resultados e descarta automaticamente *playbacks*, *karaokês*, *covers* e versões indesejadas (mantendo versões ao vivo quando a faixa original é ao vivo).
- **Downloads paralelos** (até 3 simultâneos) com **cancelamento real** dos processos em andamento.
- **Suporte opcional a `cookies.txt`** com fallback automático com/sem cookies quando o YouTube exige login ou bloqueia por anti-bot.
- **Modo console** disponível para quem preferir terminal (`main.py`).
- **Logs claros** na interface e em `BibliotecaOffline.log`.

---

## Como usar (Windows)

1. Baixe o **`BibliotecaOffline_Setup_v2.0.4.exe`** na aba [**Releases**](https://github.com/edilsoncharneski-prog/biblioteca-offline/releases/latest).
2. Execute o instalador e abra o **Biblioteca Offline**.
3. Cole a URL pública de uma **playlist**, **álbum** ou **faixa** do Spotify.
4. Escolha a pasta de destino (padrão: `C:\Users\SEU_USUARIO\Music\Biblioteca Offline`).
5. Clique em **Iniciar Download**.

### Sobre `cookies.txt` (opcional)

Quando o YouTube bloquear downloads por login/anti-bot, coloque um arquivo `cookies.txt` válido (formato Netscape) em:

```text
C:\Users\SEU_USUARIO\Music\Biblioteca Offline\cookies.txt
```

Estrutura esperada na pasta de dados do app:

```text
C:\Users\SEU_USUARIO\Music\Biblioteca Offline\
├── cookies.txt
└── BibliotecaOffline.log
```

A própria interface possui um botão **Ajuda cookies** com o passo a passo e um indicador verde/vermelho.

---

## Desenvolvimento

### Requisitos

- Python 3.11 ou superior.
- Dependências de `requirements.txt`.
- `ffmpeg.exe`, `ffprobe.exe`, `yt-dlp.exe` e `deno.exe` na raiz do projeto para embutir no build.

### Instalação local

```bash
python -m pip install -r requirements.txt
```

### Execução

```bash
# Interface gráfica
python main_gui.py

# Modo console
python main.py
```

### Testes

```bash
python -m unittest discover -s tests -v
```

### Build (PyInstaller + Inno Setup)

Gerar executável:

```bash
python -m PyInstaller --noconfirm --clean --distpath dist_v2 BibliotecaOffline.spec
```

Gerar instalador com Inno Setup:

```text
installer/BibliotecaOffline.iss
release/BibliotecaOffline_Setup_v2.0.4.exe
```

---

## Changelog

Histórico completo em [CHANGELOG.md](CHANGELOG.md).

### v2.0.4

- Corrige a escolha de vídeos em faixas com `" - Ao Vivo"` no título (passa título e artista separados ao score e usa `rsplit` como fallback).
- Penaliza/descarta álbuns e DVDs completos (`album completo`, `dvd completo`, `full album`, `completo`) e vídeos com duração acima de 15 minutos.
- Corrige normalização de unidade raiz sem barra (ex.: `D:` → `D:\`), evitando criação de pasta duplicada.
- Adiciona testes de regressão em `tests/test_core.py` (15/15 OK).

### v2.0.3

- `yt-dlp.exe` atualizado (`2026.08.19` → `2026.12.12`) corrigindo falhas `HTTP 403` no download de áudio.
- Mensagem explícita para erros `HTTP 403 Forbidden`.
- Filtro de termos suspeitos no YouTube com limites de palavra (`\b`), evitando falsos positivos como *"Alive"*, *"Deliverance"*, *"Discovery"* e *"Recovery"*.
- Cancelamento real na interface com `threading.Event` e encerramento imediato dos processos `yt-dlp`.
- Busca no YouTube interrompe variações de termo ao detectar anti-bot/login/rate-limit.
- Nomes de arquivo padronizados em `Artista - Titulo.mp3` com `--no-overwrites` (pula downloads já existentes).
- Extração do caminho do MP3 lendo apenas `stdout`, migração de cookies executada apenas na inicialização e splash reduzida para 800ms.
- Remoção de duplicação em `core/spotify_parser.py` e adição de testes unitários em `tests/test_core.py`.

### v2.0.2

- Correção da extração de capa (`cover_url`) em álbuns e faixas avulsas do Spotify via embed (`visualIdentity.image`), priorizando `640x640`.
- Repasse automático da capa da coleção (`default_cover_url`) para faixas sem imagem própria.

### v2.0.1

- Proibição estrita de download de playbacks no Spotify e no YouTube, com `ytsearch10` e termos alternativos.
- Correção de falso-positivo em faixas ao vivo (`allowed_live`) e fallback de busca sem cookies.

### v2.0.0

- Metadados estruturados com `TrackInfo`, tags ID3v2.3 via `mutagen` e cache local de capas JPEG/PNG.
- Atualização do `yt-dlp` para corrigir falhas `HTTP 403`.

### v1.0.11

- Unificação da lógica de download no `core/` (GUI e console com o mesmo pipeline).
- Retry automático com/sem cookies conforme o erro.
- Descarte de resultados suspeitos (karaokê, cover, live indevido) antes da pontuação.

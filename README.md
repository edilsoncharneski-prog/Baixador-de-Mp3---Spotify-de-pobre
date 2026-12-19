# Biblioteca Offline

Aplicativo em Python para montar uma biblioteca local de musicas em MP3 a partir de uma playlist ou album publico do Spotify. O app le a lista de faixas, monta buscas no YouTube e chama `yt-dlp.exe` diretamente para baixar e converter o audio com FFmpeg.

Versao atual: `v2.0.3`

## Recursos

- Interface grafica em `customtkinter`.
- Pasta padrao em `C:\Users\SEU_USUARIO\Music\Biblioteca Offline`.
- Suporte opcional a `cookies.txt` em `C:\Users\SEU_USUARIO\Music\Biblioteca Offline` quando o YouTube exige sessao.
- Log claro na interface e em `BibliotecaOffline.log`.
- Registro de URL processada, comando externo, pasta de saida e erro real retornado por `yt-dlp`/FFmpeg.

## Requisitos

- Python 3.11 ou superior para desenvolvimento.
- Dependencias de `requirements.txt`.
- `ffmpeg.exe` e `ffprobe.exe` na raiz do projeto para embutir no build.
- `yt-dlp.exe` instalado pelo pacote `yt-dlp` ou disponivel na raiz/PATH.

Instalacao local:

```bash
python -m pip install -r requirements.txt
```

Execucao da interface:

```bash
python main_gui.py
```

Execucao em modo console:

```bash
python main.py
```

## Build

Gerar executavel:

```bash
python -m PyInstaller BibliotecaOffline.spec
```

Saida esperada:

```text
dist/BibliotecaOffline.exe
```

Gerar instalador com Inno Setup:

```text
installer/BibliotecaOffline.iss
release/BibliotecaOffline_Setup_v2.0.3.exe
```

## Cookies

Quando o YouTube bloquear por login/anti-bot, coloque um arquivo `cookies.txt` valido em `C:\Users\SEU_USUARIO\Music\Biblioteca Offline`. O app usa cookies primeiro e so tenta sem cookies se o YouTube nao entregar um formato baixavel.

Estrutura esperada na pasta de dados do usuario:

```text
C:\Users\SEU_USUARIO\Music\Biblioteca Offline\
cookies.txt
BibliotecaOffline.log
```

## Changelog

Historico completo em [CHANGELOG.md](CHANGELOG.md).

### v2.0.3

- Filtro de termos suspeitos no YouTube com limites de palavra (`\b`), evitando falsos positivos como *"Alive"*, *"Deliverance"*, *"Discovery"* e *"Recovery"*.
- Cancelamento real na interface com `threading.Event` e encerramento imediato dos processos `yt-dlp`.
- Busca no YouTube interrompe variacoes de termo ao detectar anti-bot/login/rate-limit.
- Nomes de arquivo padronizados em `Artista - Titulo.mp3` com `--no-overwrites` (pula downloads ja existentes).
- Extracao do caminho do MP3 lendo apenas `stdout`, migracao de cookies executada apenas na inicializacao e splash reduzida para 800ms.
- Remocao de duplicacao em `core/spotify_parser.py` e adicao de testes unitarios em `tests/test_core.py`.

### v2.0.2

- Correcao da extracao de capa (`cover_url`) em albuns e faixas avulsas do Spotify via embed (`visualIdentity.image`), priorizando `640x640`.
- Repasse automatico da capa da colecao (`default_cover_url`) para faixas sem imagem propria.

### v2.0.1

- Proibicao estrita de download de playbacks no Spotify e no YouTube, com `ytsearch10` e termos alternativos.
- Correcao de falso-positivo em faixas ao vivo (`allowed_live`) e fallback de busca sem cookies.

### v2.0.0

- Metadados estruturados com `TrackInfo`, tags ID3v2.3 via `mutagen` e cache local de capas JPEG/PNG.
- Atualizacao do `yt-dlp` para corrigir falhas `HTTP 403`.

### v1.0.11

- Unifica toda a logica de download no `core/`: modo GUI e console passam a usar exatamente o mesmo pipeline.
- Retry automatico com/sem cookies conforme o erro (403/formato invalido sem cookies; anti-bot com cookies).
- Descarta automaticamente resultados suspeitos (karaoke, cover, live etc.) antes da escolha por score.
- Modo console ganha busca pontuada, Deno, paralelismo e pasta de saida com nome da playlist.

### v1.0.10

- Acelera playlists grandes com busca mais leve no YouTube e ate 3 downloads/conversoes em paralelo.
- Mantem cookies, yt-dlp independente e runtime JavaScript da v1.0.9.

### v1.0.9

- Inclui o runtime JavaScript necessario para o `yt-dlp` resolver o desafio do YouTube e usar cookies sem perder os formatos de audio.

### v1.0.8

- Inclui a versao independente do `yt-dlp.exe` no instalador, sem depender do Python instalado no computador.

### v1.0.7

- Adiciona suporte a URLs de faixa individual do Spotify.
- Avalia cinco resultados do YouTube e escolhe pelo score de titulo, artista, canal e tipo de versao.

### v1.0.6

- Adiciona suporte a links publicos de album do Spotify.

### v1.0.5

- Aceita formatos adicionais de links de playlist do Spotify antes de validar a URL.

### v1.0.4

- Preserva espacos, acentos e caracteres comuns nos nomes dos arquivos MP3 baixados.

### v1.0.3

- Renomeia o produto para Biblioteca Offline.
- Troca o download para chamada direta de `yt-dlp.exe` com argumentos estruturados.
- Adiciona logs detalhados de URL, comando, saida, pasta e erro real.
- Atualiza metadados do executavel, instalador e pasta padrao.
- Remove referencias visuais/textuais aos nomes antigos.

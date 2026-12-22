# Changelog

## [2.0.4] - 2026-12-21

### Fixed

- Score do YouTube (`core/youtube.py` e `core/downloader.py`) agora recebe `track_name` e `artist_name` separados e usa `rsplit(" - ", 1)` como fallback, evitando que faixas com `" - Ao Vivo"` percam a identificação de ao vivo e sejam penalizadas.
- Penalidade/descarte para vídeos de álbum/DVD completo (`album completo`, `dvd completo`, `full album`, `completo`) quando ausentes da busca original.
- Descarte automático (`-500`) para vídeos com duração acima de 15 minutos (`MAX_TRACK_DURATION_SECONDS = 900`).
- `normalize_destination_path` (`ui/app.py`) agora normaliza unidade raiz sem barra (ex.: `D:` → `D:\`), evitando criação de pasta duplicada.

### Added

- Testes de regressão em `tests/test_core.py` para `split_track_search_query`, escolha de faixa ao vivo vs álbum completo e limite de duração (15/15 OK).

### Packaging

- Versão do produto atualizada para `2.0.4`.
- Executável: `release/BibliotecaOffline_v2.0.4.exe`.
- Instalador Inno Setup: `release/BibliotecaOffline_Setup_v2.0.4.exe`.
- SHA-256 do instalador: `25B6E440755E0E9BA60574D3F98B598611B7824CACC6838076809A38ED5FA00E`.

## [2.0.3] - 2026-12-19

### Fixed

- Filtro de termos suspeitos no YouTube (`core/youtube.py`) passa a usar limites de palavra (`\b`), evitando falsos positivos em títulos como *"Alive"*, *"Deliverance"*, *"Discovery"* e *"Recovery"*.
- Cancelamento real na interface (`ui/app.py` e `core/downloader.py`) usando `threading.Event` e `subprocess.Popen` com encerramento imediato dos processos `yt-dlp` em execução.
- Busca no YouTube (`find_youtube_result`) interrompe variações de query imediatamente ao detectar bloqueio anti-bot/login ou rate-limit (evitando retries redundantes).
- Extração do caminho do MP3 em `_run_yt_dlp_download` passa a ler apenas `stdout`, sem misturar `stderr`.
- Migração de `cookies.txt` legado executada apenas uma vez na inicialização da UI, eliminando I/O repetido a cada 2 segundos.
- `summarize_download_error` agora relata explicitamente erros `HTTP Error 403` / `Forbidden`.
- `yt-dlp.exe` atualizado de `2026.08.19` para `2026.12.12` (corrigindo `HTTP 403` no download de áudio).

### Changed

- Arquivos MP3 passam a usar nome padronizado `Artista - Titulo.mp3` (sanitizado para Windows) e `--no-overwrites`, pulando downloads já existentes com tamanho > 0.
- Eliminação de duplicação em `core/spotify_parser.py` (`extract_playlist_data` delega para `extract_playlist_data_with_metadata`).
- Splash screen reduzida de 3s para 800ms.
- `README.md` atualizado para a versão `v2.0.3`.

### Added

- Testes unitários em `tests/test_core.py` cobrindo filtros do YouTube, helpers do downloader e parser do Spotify.

### Packaging

- Versão do produto atualizada para `2.0.3`.
- Executável: `release/BibliotecaOffline_v2.0.3.exe`.
- Instalador Inno Setup: `release/BibliotecaOffline_Setup_v2.0.3.exe`.
- SHA-256 do instalador: `9E6D1F7E2A1F5368FD13AF77533227D403C8087C5AD9CCF873A0F071A54A7414`.

## [2.0.2] - 2026-11-06

### Fixed

- Correção da extração de capa (`cover_url`) em álbuns e faixas avulsas do Spotify via página embed (`visualIdentity.image`), priorizando a maior resolução disponível (`640x640`).
- Repasse automático da capa do álbum/coleção (`default_cover_url`) para todas as faixas de `trackList` quando os itens individuais do embed não trazem imagem própria.

### Packaging

- Versão do produto atualizada para `2.0.2`.
- Executável: `release/BibliotecaOffline_v2.0.2.exe`.
- Instalador Inno Setup: `release/BibliotecaOffline_Setup_v2.0.2.exe`.
- SHA-256 do instalador: `DCC46C902F942AFE6BC69B6556AAB85F45A42384C5A5B7F3108C05237D6BAD9A`.

## [2.0.1] - 2026-10-14

### Added

- Proibição estrita de download de playbacks no programa:
  - Filtro automático no Spotify para detectar e ignorar faixas de playback em playlists e álbuns (ex.: `- Playback`, `(Playback)`, `Karaokê`, `Backing Track`).
  - Bloqueio imediato na seleção do YouTube para descartar qualquer vídeo ou canal de playback/karaokê (`BAD_RESULT_TERMS` e `BAD_CHANNEL_TERMS`).
  - Bloqueio preventivo na função `download_music` para impedir requisições diretas de playbacks.
  - Expansão da consulta do YouTube para 10 candidatos (`ytsearch10`) com retries automáticos usando termos de áudio oficial caso a busca inicial contenha apenas playbacks descartados.

### Fixed

- Correção do descarte falso-positivo de faixas ao vivo quando a faixa original do Spotify é uma versão ao vivo (`allowed_live`).
- Correção do fallback de busca sem cookies quando a consulta inicial com cookies falha.

### Packaging

- Versão do produto atualizada para `2.0.1`.
- Executável: `release/BibliotecaOffline_v2.0.1.exe`.
- Instalador Inno Setup: `release/BibliotecaOffline_Setup_v2.0.1.exe`.
- SHA-256 do instalador: `F38044D80402D195599BF554A4F3293025D7FDA47E04BECF28F6E57846422886`.

## [2.0.0] - 2026-10-03

### Added

- Metadados Spotify estruturados com `TrackInfo`.
- Tags ID3 nos arquivos MP3 usando `mutagen`.
- Título, artista, álbum, número da faixa e número do disco quando disponíveis.
- Download e cache local da capa do álbum.
- Validação de formato JPEG/PNG para capas incorporadas.
- Descoberta do caminho final gerado pelo `yt-dlp` após a conversão.

### Maintained

- Interface gráfica em `customtkinter`.
- Modo console.
- Busca pontuada no YouTube.
- Cookies, retries automáticos e runtime Deno.
- Até três downloads simultâneos.
- Logs técnicos e resumo de progresso.
- Empacotamento standalone com PyInstaller.

### Fixed

- Correção da atualização do indicador de downloads paralelos quando a fila usa metadados `TrackInfo`.
- Correção da extração das capas Spotify em `albumOfTrack.coverArt.sources`.
- Atualização do `yt-dlp` para `2026.08.19` para corrigir falhas `HTTP 403` do YouTube.

### Packaging

- Versão do produto atualizada para `2.0.0`.
- Executável: `release/BibliotecaOffline_v2.0.0.exe`.
- Instalador Inno Setup: `release/BibliotecaOffline_Setup_v2.0.0.exe`.
- SHA-256 do instalador: `8CBC8E6C3567A590E4100BC887AF6548F254DE601269DFC0655DE4FE663DBC0B`.
- O instalador inclui o executável PyInstaller, FFmpeg, FFprobe, yt-dlp e Deno.

### Backup

- Snapshot anterior à implementação salvo na tag Git `backup-pre-v2.0`.

## [1.0.11]

- Versão anterior com pipeline unificado de download, retries com/sem cookies, seleção pontuada de resultados e paralelismo.

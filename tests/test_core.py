import unittest
from unittest.mock import patch

from core.downloader import (
    build_output_stem,
    sanitize_filename,
    should_retry_with_cookies,
    should_retry_without_cookies,
    summarize_download_error,
)
from core.models import TrackInfo
from core.spotify_parser import (
    extract_playlist_data,
    extract_spotify_collection,
    extract_track_info_from_embed_data,
)
from core.youtube import (
    choose_youtube_result,
    contains_bad_result_term,
    score_youtube_candidate,
    split_track_search_query,
)


class TestYouTubeFilter(unittest.TestCase):
    def test_no_false_positive_for_live_substring(self) -> None:
        self.assertFalse(
            contains_bad_result_term("Pearl Jam - Alive (Official Audio)", "Alive - Pearl Jam")
        )
        self.assertFalse(
            contains_bad_result_term("Opeth - Deliverance", "Deliverance - Opeth")
        )

    def test_no_false_positive_for_cover_substring(self) -> None:
        self.assertFalse(
            contains_bad_result_term("Daft Punk - Discovery", "Discovery - Daft Punk")
        )
        self.assertFalse(
            contains_bad_result_term("Eminem - Recovery", "Recovery - Eminem")
        )

    def test_rejects_playback_and_karaoke(self) -> None:
        self.assertTrue(
            contains_bad_result_term("Evidencias (Playback)", "Evidencias - Chitaozinho")
        )
        self.assertTrue(
            contains_bad_result_term("Evidencias Karaokê", "Evidencias - Chitaozinho")
        )
        self.assertTrue(
            contains_bad_result_term(
                "Evidencias - Chitaozinho",
                "Evidencias - Chitaozinho",
                channel="PBK Oficial",
            )
        )

    def test_allows_live_when_source_is_live(self) -> None:
        self.assertFalse(
            contains_bad_result_term(
                "Skank - Resposta (Ao Vivo)",
                "Resposta - Ao Vivo - Skank",
                allowed_live=True,
            )
        )

    def test_score_does_not_penalize_alive_as_live(self) -> None:
        score, _ = score_youtube_candidate(
            {"title": "Alive (Official Audio)", "channel": "Pearl Jam - Topic"},
            "Alive - Pearl Jam",
        )
        self.assertGreater(score, 50)

    def test_split_track_search_query_handles_ao_vivo_hyphen(self) -> None:
        track, artist = split_track_search_query("Diferentão - Ao Vivo - Dilsinho")
        self.assertEqual(track, "Diferentão - Ao Vivo")
        self.assertEqual(artist, "Dilsinho")

    def test_rejects_full_album_and_prefers_live_track(self) -> None:
        entries = [
            {
                "title": "Dilsinho - Pagode do Diferentão 2 (Completo)",
                "channel": "Dilsinho",
                "url": "https://www.youtube.com/watch?v=fullalbum",
            },
            {
                "title": "Dilsinho - Diferentão (Ao Vivo)",
                "channel": "Dilsinho",
                "url": "https://www.youtube.com/watch?v=singletrack",
            },
        ]
        selected, _ = choose_youtube_result(
            entries,
            "Diferentão - Ao Vivo - Dilsinho",
            track_name="Diferentão - Ao Vivo",
            artist_name="Dilsinho",
        )
        self.assertIsNotNone(selected)
        self.assertEqual(selected["target"], "https://www.youtube.com/watch?v=singletrack")

    def test_rejects_excessive_duration_video(self) -> None:
        entries = [
            {
                "title": "Dilsinho - Diferentão (Ao Vivo)",
                "channel": "Dilsinho",
                "duration": 3600,
                "url": "https://www.youtube.com/watch?v=toolong",
            },
        ]
        selected, _ = choose_youtube_result(
            entries,
            "Diferentão - Ao Vivo - Dilsinho",
            track_name="Diferentão - Ao Vivo",
            artist_name="Dilsinho",
        )
        self.assertIsNone(selected)


class TestDownloaderHelpers(unittest.TestCase):
    def test_sanitize_filename_removes_invalid_chars(self) -> None:
        self.assertEqual(sanitize_filename('A/B:C*D?E"F<G>H|I.'), "ABCDEFGH I".replace(" ", ""))

    def test_build_output_stem(self) -> None:
        track = TrackInfo(title="Tempo Perdido", artist="Legiao Urbana")
        self.assertEqual(build_output_stem(track), "Legiao Urbana - Tempo Perdido")

    def test_retry_markers(self) -> None:
        self.assertTrue(should_retry_with_cookies("Sign in to confirm you're not a bot"))
        self.assertTrue(should_retry_without_cookies("HTTP Error 403: Forbidden"))
        self.assertFalse(should_retry_with_cookies("Video unavailable"))

    def test_summarize_403_error(self) -> None:
        msg = summarize_download_error("ERROR: unable to download video data: HTTP Error 403: Forbidden")
        self.assertIn("403", msg)


class TestSpotifyParser(unittest.TestCase):
    def test_extract_spotify_collection(self) -> None:
        self.assertEqual(
            extract_spotify_collection("https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"),
            ("playlist", "37i9dQZF1DXcBWIGoYBM5M"),
        )
        self.assertEqual(
            extract_spotify_collection("spotify:album:4aawyAB9vmqN3uQ7FjRGTy"),
            ("album", "4aawyAB9vmqN3uQ7FjRGTy"),
        )

    def test_embed_default_cover_url_fallback(self) -> None:
        embed_data = {
            "props": {
                "pageProps": {
                    "state": {
                        "data": {
                            "entity": {
                                "visualIdentity": {
                                    "image": [
                                        {"url": "https://example.com/small.jpg", "maxWidth": 300, "maxHeight": 300},
                                        {"url": "https://example.com/large.jpg", "maxWidth": 640, "maxHeight": 640},
                                    ]
                                },
                                "trackList": [
                                    {"title": "Faixa 1", "subtitle": "Artista 1"},
                                ],
                            }
                        }
                    }
                }
            }
        }
        tracks = extract_track_info_from_embed_data(embed_data, album_name="Meu Album")
        self.assertEqual(len(tracks), 1)
        self.assertEqual(tracks[0].cover_url, "https://example.com/large.jpg")
        self.assertEqual(tracks[0].album, "Meu Album")

    def test_extract_playlist_data_delegates_to_metadata(self) -> None:
        mock_tracks = [TrackInfo(title="Faixa A", artist="Artista A")]
        with patch(
            "core.spotify_parser.extract_playlist_data_with_metadata",
            return_value=("playlist", "Minha Playlist", mock_tracks),
        ) as mocked:
            result = extract_playlist_data("https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M")
            mocked.assert_called_once()
            self.assertEqual(result, ("playlist", "Minha Playlist", ["Faixa A - Artista A"]))


if __name__ == "__main__":
    unittest.main()

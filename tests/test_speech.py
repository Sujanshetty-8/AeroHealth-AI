import unittest
import wave
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO

from tools.speech import kannada_speech_text, kannada_wav


class KannadaSpeechTest(unittest.TestCase):
    def test_doctor_title_and_slot_list(self):
        self.assertEqual(
            kannada_speech_text("ಡಾ. ರಾಹುಲ್: 10:00 AM, 10:30 AM, 12:00 PM, 02:30 PM."),
            "ಡಾಕ್ಟರ್ ರಾಹುಲ್: ಹತ್ತು ಏ ಎಂ, ಹತ್ತು ಮೂವತ್ತು ಏ ಎಂ, ಹನ್ನೆರಡು ಪೀ ಎಂ, ಎರಡು ಮೂವತ್ತು ಪೀ ಎಂ.",
        )

    def test_title_and_time_variants(self):
        self.assertEqual(kannada_speech_text("dr.rahul"), "ಡಾಕ್ಟರ್ rahul")
        self.assertEqual(kannada_speech_text("Dr Priya"), "ಡಾಕ್ಟರ್ Priya")
        self.assertEqual(kannada_speech_text("ಡಾ.ರಾಹುಲ್"), "ಡಾಕ್ಟರ್ ರಾಹುಲ್")
        self.assertEqual(kannada_speech_text("೧೧:೧೫ am"), "ಹನ್ನೊಂದು ಹದಿನೈದು ಏ ಎಂ")
        self.assertEqual(kannada_speech_text("3:45p.m."), "ಮೂರು ನಲವತ್ತೈದು ಪೀ ಎಂ.")
        self.assertEqual(kannada_speech_text("9 AM"), "ಒಂಬತ್ತು ಏ ಎಂ")

    def test_preserves_unrelated_text_and_invalid_times(self):
        text = "ಡಾಕ್ಟರ್ ರಾಹುಲ್, 9876543210, 12/02/2026, 13:00 PM, 10:65 AM, 10:00"
        self.assertEqual(kannada_speech_text(text), text)

    def test_kannada_produces_non_silent_pcm(self):
        with wave.open(BytesIO(kannada_wav("ನಮಸ್ಕಾರ, ನೀವು ಹೇಗಿದ್ದೀರಿ?"))) as audio:
            self.assertEqual(audio.getnchannels(), 1)
            self.assertEqual(audio.getsampwidth(), 2)
            self.assertGreater(audio.getnframes(), audio.getframerate() // 2)
            self.assertTrue(any(audio.readframes(audio.getnframes())))

    def test_concurrent_replies_have_separate_audio(self):
        with ThreadPoolExecutor(max_workers=2) as pool:
            short, long = pool.map(kannada_wav, [
                "ನಮಸ್ಕಾರ",
                "ನಮಸ್ಕಾರ, ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು?",
            ])
        self.assertGreater(len(long), 2 * len(short))

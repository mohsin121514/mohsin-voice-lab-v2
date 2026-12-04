
import os
import uuid
from pathlib import Path

class VoiceEngine:
    def __init__(self):
        self.model = None
        self.status = "not_loaded"
        self.output_dir = Path("outputs")
        self.output_dir.mkdir(exist_ok=True)

        self.model_id = os.getenv(
            "TTS_MODEL",
            "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice"
        )

    def get_status(self):
        return {
            "engine": "Qwen3-TTS",
            "model": self.model_id,
            "status": self.status
        }

    def load_model(self):
        if self.model is not None:
            return

        import torch
        from qwen_tts import Qwen3TTSModel

        device = "cuda:0" if torch.cuda.is_available() else "cpu"
        dtype = torch.float16 if torch.cuda.is_available() else torch.float32

        self.model = Qwen3TTSModel.from_pretrained(
            self.model_id,
            device_map=device,
            dtype=dtype
        )

        self.status = "ready"

    def generate(self, text, language="English", voice="Ryan"):
        import soundfile as sf

        if language not in ["English", "Russian"]:
            raise ValueError("Unsupported language")

        self.load_model()

        wavs, sample_rate = self.model.generate_custom_voice(
            text=text,
            language=language,
            speaker=voice
        )

        output_file = self.output_dir / f"{uuid.uuid4().hex}.wav"
        sf.write(str(output_file), wavs[0], sample_rate)

        return str(output_file)


voice_engine = VoiceEngine()

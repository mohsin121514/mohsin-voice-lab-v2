
import os
import torch
import soundfile as sf
from pathlib import Path

class VoiceEngine:
    def __init__(self):
        self.status = "not_connected"
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.output_dir = Path("outputs")
        self.output_dir.mkdir(exist_ok=True)

    def get_status(self):
        return {
            "engine": "Qwen3-TTS",
            "status": self.status,
            "device": self.device,
            "message": "AI voice engine is being prepared."
        }

    def generate(self, text, language="English", voice="Default"):
        if self.model is None:
            raise RuntimeError("AI voice model is not connected yet.")

        audio, sample_rate = self.model.generate_voice(
            text=text,
            language=language,
            voice=voice
        )

        output_file = self.output_dir / "generated_voice.wav"
        sf.write(str(output_file), audio, sample_rate)

        return str(output_file)


voice_engine = VoiceEngine()

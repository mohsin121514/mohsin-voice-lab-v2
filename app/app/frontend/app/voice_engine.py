import os
import subprocess
import tempfile
import urllib.request
import numpy as np
import soundfile as sf
from kokoro import KPipeline

_pipeline = None

VOICES = {
    "en": ["af_heart"],
    "ru": ["ru_RU-denis-medium", "ru_RU-irina-medium"]
}

def get_kokoro():
    global _pipeline
    if _pipeline is None:
        _pipeline = KPipeline(lang_code="a")
    return _pipeline

def download_piper_model(voice):
    model_dir = "models/piper"
    os.makedirs(model_dir, exist_ok=True)

    model_path = os.path.join(model_dir, voice + ".onnx")
    config_path = model_path + ".json"

    base_url = (
        "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
        "ru/ru_RU/" + voice.replace("ru_RU-", "") + "/medium/"
    )

    if not os.path.exists(model_path):
        urllib.request.urlretrieve(
            base_url + voice + ".onnx", model_path
        )

    if not os.path.exists(config_path):
        urllib.request.urlretrieve(
            base_url + voice + ".onnx.json", config_path
        )

    return model_path

def generate_audio(text, language, voice, speed, output_path):
    if language == "en":
        pipeline = get_kokoro()
        chunks = []

        for _, _, audio in pipeline(
            text, voice=voice, speed=speed
        ):
            chunks.append(np.asarray(audio))

        if not chunks:
            raise RuntimeError("Kokoro produced no audio")

        audio = np.concatenate(chunks)
        sf.write(output_path, audio, 24000)
        return

    if language == "ru":
        model_path = download_piper_model(voice)

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False,
            encoding="utf-8"
        ) as text_file:
            text_file.write(text)
            text_path = text_file.name

        try:
            with open(text_path, "r", encoding="utf-8") as source:
                subprocess.run(
                    [
                        "piper",
                        "--model", model_path,
                        "--output_file", output_path
                    ],
                    stdin=source,
                    check=True
                )
        finally:
            os.remove(text_path)
        return

    raise ValueError("Unsupported language")

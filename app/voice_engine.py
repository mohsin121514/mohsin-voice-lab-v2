class VoiceEngine:
    def __init__(self):
        self.status = "not_connected"

    def get_status(self):
        return {
            "engine": "MOHSIN VOICE LAB",
            "status": self.status,
            "message": "Voice engine is waiting for AI model integration."
        }


voice_engine = VoiceEngine()

import torch
import numpy as np
import uuid
from transformers import VitsModel, AutoTokenizer
from scipy.signal import resample
from livekit.agents import tts
from livekit.agents.types import DEFAULT_API_CONNECT_OPTIONS

class SwahiliTTS(tts.TTS):
    def __init__(self):
        super().__init__(
            capabilities=tts.TTSCapabilities(streaming=False),
            sample_rate=48000,
            num_channels=1,
        )
        print("Loading Swahili voice model (first time may take a minute)...")
        self._model = VitsModel.from_pretrained("facebook/mms-tts-swh")
        self._tokenizer = AutoTokenizer.from_pretrained("facebook/mms-tts-swh")
        self._orig_rate = self._model.config.sampling_rate
        print("✅ Swahili voice ready!")

    def synthesize(self, text: str, *, conn_options=DEFAULT_API_CONNECT_OPTIONS) -> tts.ChunkedStream:
        return SwahiliStream(tts=self, input_text=text, conn_options=conn_options)


class SwahiliStream(tts.ChunkedStream):
    def __init__(self, *, tts: "SwahiliTTS", input_text: str, conn_options=DEFAULT_API_CONNECT_OPTIONS):
        super().__init__(tts=tts, input_text=input_text, conn_options=conn_options)
        self._tts = tts
        self._input_text = input_text

    async def _run(self, output_emitter: tts.AudioEmitter) -> None:
        inputs = self._tts._tokenizer(self._input_text, return_tensors="pt")

        with torch.no_grad():
            waveform = self._tts._model(**inputs).waveform[0].numpy()

        # Resample 16kHz → 48kHz
        num_samples = int(len(waveform) * 48000 / self._tts._orig_rate)
        waveform_48k = resample(waveform, num_samples).astype(np.float32)

        # Convert to 16-bit PCM bytes
        pcm_bytes = (waveform_48k * 32767).astype(np.int16).tobytes()

        output_emitter.initialize(
            request_id=str(uuid.uuid4()),
            sample_rate=48000,
            num_channels=1,
            mime_type="audio/pcm",
        )
        output_emitter.push(pcm_bytes)
        output_emitter.end_input()

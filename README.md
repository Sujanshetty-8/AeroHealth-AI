## Kannada voice chat

Install the Python dependencies and download the [Piper Kannada voice](https://huggingface.co/rhasspy/piper-voices/tree/main/kn/kn_IN/google/medium) once from the project root.

```sh
python -m pip install -r requirements.txt
python -m piper_tts.download_voices --download-dir models/piper kn_IN-google-medium
```

Keep the ONNX model and its JSON configuration together in `models/piper/`. Kannada speech synthesis runs locally on the CPU. The model uses the [OpenSLR 79 Kannada dataset](https://openslr.org/79/) under CC BY-SA 4.0.

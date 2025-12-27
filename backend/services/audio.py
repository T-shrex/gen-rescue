import whisper

# load a small model for CPU-friendly use; change to 'base' or 'small' as needed
model = whisper.load_model("base")


def speech_to_text(file):
    # `file` is a FastAPI UploadFile
    audio_bytes = file.file.read()
    # whisper expects a filename or audio array; write to temp file
    import tempfile

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as tmp:
        tmp.write(audio_bytes)
        tmp.flush()
        result = model.transcribe(tmp.name)

    return result.get("text", "")

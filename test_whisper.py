import whisper


model = whisper.load_model(
    "base"
)


result = model.transcribe(
    "voice.wav"
)


print(
    "You said:"
)


print(
    result["text"]
)
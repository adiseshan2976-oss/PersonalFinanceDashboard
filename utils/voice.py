import sounddevice as sd
from scipy.io.wavfile import write
import whisper


RATE = 16000
SECONDS = 5


model = whisper.load_model("base")



def record_voice():

    print("Listening...")


    audio = sd.rec(
        int(SECONDS * RATE),
        samplerate=RATE,
        channels=1
    )


    sd.wait()


    write(
        "voice.wav",
        RATE,
        audio
    )


    print("Saved")



def speech_to_text():

    result = model.transcribe(
        "voice.wav"
    )


    return result["text"]
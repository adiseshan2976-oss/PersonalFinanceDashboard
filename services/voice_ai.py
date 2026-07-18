import whisper
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import subprocess
import os


MODEL = None



def load_whisper():

    global MODEL


    if MODEL is None:

        MODEL = whisper.load_model(
            "base"
        )


    return MODEL





def speak(text):

    try:

        subprocess.run(
            [
                "say",
                text
            ]
        )

    except Exception as e:

        print(
            "Speaker error:",
            e
        )







def record_audio(
    filename="voice_input.wav",
    duration=5,
    samplerate=16000
):

    print(
        "🎙️ Listening..."
    )


    recording = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype="float32"
    )


    sd.wait()



    audio = np.squeeze(
        recording
    )



    wav.write(
        filename,
        samplerate,
        audio
    )


    return filename






def speech_to_text():


    filename = record_audio()



    model = load_whisper()



    result = model.transcribe(
        filename,
        fp16=False
    )



    text = result["text"].strip()



    print(
        "You said:",
        text
    )



    return text







def finance_voice_answer(
    question,
    user_id
):


    from database.finance import (
        get_total_income,
        get_total_expense
    )


    question = question.lower()



    if "income" in question:


        income = get_total_income(
            user_id
        )


        return (
            f"Your total income is "
            f"{income} rupees"
        )



    elif "expense" in question:


        expense = get_total_expense(
            user_id
        )


        return (
            f"Your total expense is "
            f"{expense} rupees"
        )



    elif "balance" in question:


        income = get_total_income(
            user_id
        )


        expense = get_total_expense(
            user_id
        )


        balance = income - expense


        return (
            f"Your balance is "
            f"{balance} rupees"
        )



    else:


        return (
            "Sorry, ask about income, "
            "expense or balance."
        )







def start_voice_assistant(
    user_id
):


    question = speech_to_text()



    if not question:


        answer = (
            "Sorry, I could not hear you."
        )


    else:


        answer = finance_voice_answer(
            question,
            user_id
        )



    print(
        "AI:",
        answer
    )



    speak(
        answer
    )



    return answer

def continuous_voice_assistant(
    user_id
):


    while True:


        question = speech_to_text()



        if not question:

            speak(
                "I could not hear you"
            )

            continue



        question_lower = question.lower()



        if (
            "stop" in question_lower
            or
            "exit" in question_lower
            or
            "quit" in question_lower
        ):


            speak(
                "Goodbye"
            )


            return "Voice assistant stopped"




        answer = finance_voice_answer(
            question,
            user_id
        )



        print(
            "AI:",
            answer
        )


        speak(
            answer
        )
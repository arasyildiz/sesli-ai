from scipy.io.wavfile import write
import sounddevice
import whisper
import streamlit as st
from dotenv import load_dotenv
import os
import anthropic
import pyttsx3
load_dotenv()

duration = 5
sample_rate = 44100
api_key = os.getenv("ANTHROPIC_API_KEY")
client = anthropic.Anthropic(api_key=api_key)
model = whisper.load_model("base")

def veriGonder(promt, request):
    veri = client.messages.create(model="claude-haiku-4-5", max_tokens=2000, system= promt, messages=[{"role":"user","content": request}])
    return veri.content[0].text

def sesliOku(metin):
    engine = pyttsx3.init()
    engine.say(metin)
    engine.runAndWait()

kayitButon = st.button("Kayit Al")
if kayitButon:
    kayit = sounddevice.rec(duration * sample_rate, samplerate=sample_rate, channels=1)
    sounddevice.wait()
    write("kayit.wav", sample_rate, kayit)
    yazi = model.transcribe("kayit.wav")
    metin = yazi["text"]
    
    aiCevap = veriGonder("Kısa ve öz cevap ver — çünkü cevap sesli okunacak, uzun olmasın. Doğal konuşma dilinde yaz. Türkçe konuş", metin)
    sesliOku(aiCevap)
import random
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5  # секунды записи
sample_rate = 44100
print ('Hello , я Englishcoach')
#lang = input("Введите код языка который вы хотите тренировать (например, 'en-EN' — английский, 'es-Es' — испанский): ")
#language = lang
x = 1

words_by_level = {
    "1": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "2": ["банан", "школа", "друг", "окно", "жёлтый"],
    "3": ["технология", "университет", "информация", "произношение", "воображение"]
}
while x!=0 :
    level = input('''
    1 - easy
    2 - medium
    3 - hard
    ''')

    word = random.choice(words_by_level[level])

    print('скажи слово на английском языке:')
    print(word)

    recording = sd.rec(
        int(duration * sample_rate), # длительность записи в сэмплах
        samplerate=sample_rate,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language='en-EN')
        print("Ты сказал:", text)
    except sr.UnknownValueError:
        print("Не удалось распознать речь.")
    except sr.RequestError as e:
        print(f"Ошибка сервиса: {e}")

    translator = Translator()
    translated = translator.translate(text, dest='ru')
    translated_text = translated.text

    if word == translated_text:
        print('correct!')
        x-=1 
    else:
        print('error')
        x-=1
    if x == 0 :
        print('Хочешь потренироваться еще ,то напишишь сколько раз  ты хочешь потренировать')
        print('A если ты устал , то напиши 0')
        x = int(input(''))
        
        
    
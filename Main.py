import threading
import sys
import time
import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import wave
import speech_recognition as sr
from speech_recognition import AudioData



def record_audio(rate=16000,chunk=1040):
    stop_event=threading.Event()
    threading.Thread(target=lambda:(input("Recording... Press Enter to stop.\n"), stop_event.set()),daemon=True).start()

    p=pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=rate, input=True, frames_per_buffer=chunk)
    frames = []

    while not stop_event.is_set():
        frames.append(stream.read(chunk))
    

    stream.stop_stream()
    stream.close()
    width = p.get_sample_size(pyaudio.paInt16)
    p.terminate()
    return b''.join(frames), rate, width

def save_audio(data, rate, width, filename="recording.wav"):
    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(width)
        wf.setframerate(rate)
        wf.writeframes(data)

def transcribe(data, rate, width):
    try:
        text = sr.Recognizer().recognize_google(sr.AudioData(data, rate, width))
        print(f"Transcription: {text}")
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print(f"API Error: {e}")

def plot_waveform(data,rate):
    samples = np.frombuffer(data, dtype=np.int16)
    plt.plot(np.linspace(0, len(samples) / rate, len(samples)), samples)
    plt.title("Voice Wavefrom")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.show()

if __name__ == "__main__":
    audio_data, rate, width = record_audio()
    save_audio(audio_data, rate, width)
    transcribe(audio_data, rate, width)
    plot_waveform(audio_data, rate)




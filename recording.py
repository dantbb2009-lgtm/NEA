import sounddevice as sd
import soundfile as sf
import aubio
import numpy as np
import dearpygui.dearpygui as dpg
import Queue 
import threading
import sys
import time
import GUI
import tabQueue


win_s = 4096 # fft size
hop_s = 512# hop size controls how frequent updates are
samplerate = 44100
pitch_o = aubio.pitch("default", win_s, hop_s, samplerate)
pitch_o.set_unit("midi") #sets detected pitches to be returned as their midi values
pitch_o.set_tolerance(0.8)  

results = Queue.Queue()

duration = 5



print("Recording 5 second clip")

recording = sd.rec(
    int(duration*samplerate), #calc num of samples needed
    samplerate=samplerate,
    channels=1, #only need mono audio
    dtype="float32" #stores samples as 32-bit floats
)

sd.wait()   #makes program wait until recording finished

sf.write("recording.wav", recording, samplerate) 

print("saved as recording.wav")

data, samplerate = sf.read("recording.wav")

def fileresult(indata): #indata=audio samples in this chunk (which is one channel), frames=number of frames in the chunk,                              
    s = aubio.source("recording.wav", samplerate, hop_s)

    pitches = []
    confidences = []

    total_frames = 0

    while True:
        samples, read = s()
        pitch = pitch_o(samples)[0]
        pitches += [pitch]
        confidence = pitch_o.get_confidence()
        confidences += [confidence]
        total_frames += read
        if read < hop_s: break

        results.enqueue((pitch))

fileresult(data)

while results.is_empty() != True:
    print(results.dequeue())


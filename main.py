import sounddevice as sd
import soundfile as sf
import aubio
import numpy as np
import dearpygui.dearpygui as dpg
import Queue
import threading
import sys
import time

cvolume = 0.0
notename = ""
stop_event = threading.Event()

#setting up pitch paramaters and settings
win_s = 4096 # fft size
hop_s = 512# hop size controls how frequent updates are
samplerate = 44100
pitch_o = aubio.pitch("default", win_s, hop_s, samplerate)
pitch_o.set_unit("midi") #sets detected pitches to be returned as their midi values
pitch_o.set_tolerance(0.8)

results = Queue.Queue()

def audio_stream():     #this function starts the stream from the micrphone, keeps it running until told to stop
    with sd.InputStream(channels=1, samplerate=44100, blocksize=512, callback=streamresult):    #channels 1 = mono audio(1 channel), blocksize=delivers audio to callback in chunks of 512 frames
        stop_event.wait()                                                                                                   #callback=call streamresult when a chunk arrives (so every 512 frames)

def streamresult(indata, frames, time, status): #indata=audio samples in this chunk (which is one channel), frames=number of frames in the chunk, 
    #global cvolume                              

    if status:                                  #status reports any issues with the stream, so if an error occurs, the status is printed
       print(status)

    cvolume = float(np.sqrt(np.mean(indata.astype(np.float32) ** 2))) #convert to float first so squaring does not overflow int16 values
                                                                        #calculating the rms gives the overall signal level of a chunk, which gives a general idea of volume level
    
    signal = indata[:, 0].astype(np.float32)    #[:, 0] = : means all rows, 0 means first column. So this takes the audio samples from the first channel of indata
                                                    # and coverts them to NumPys float32 data type.
    pitch = pitch_o(signal)[0]
    confidence = pitch_o.get_confidence()

    results.enqueue((pitch))




def main():
    audio_thread = threading.Thread(target=audio_stream, daemon=True)           # create thread so that the streaming can run and continuosly update whilst the code moves on to the gui
    audio_thread.start()                                                        # daemon=true lets the thread exit when the main program exits

    while True:
        result = results.dequeue()
        print(result)
        time.sleep(0.03)   




if __name__ == "__main__":
    main()

       

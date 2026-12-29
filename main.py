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

referenceFreq = 440

results = Queue.Queue()

noteNames = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def midi_to_note(midi_value):
    midiNote = int(round(midi_value))      #round to find the closest value. the terminal will print this, and the distance from this note
    name = noteNames[midiNote % 12]   #midi notes repeat in 12 note pattern         # ^ by using the cents calculation function
    octave = midiNote // 12 -1        #12 notes in an octave, so this gives the octave the note is in
    return f"{name}{octave}"            #1 is subtracted ^^^ as midi notes start at 0

def adjustPitch(pitch):
    adjustment = 12 * np.log2(440 / referenceFreq)
    adjustedPitch = pitch + adjustment
    return adjustedPitch

def audio_stream():     #this function starts the stream from the micrphone, keeps it running until told to stop
    with sd.InputStream(channels=1, samplerate=44100, blocksize=512, callback=streamresult):    #channels 1 = mono audio(1 channel), blocksize=delivers audio to callback in chunks of 512 frames
        stop_event.wait()                                                                                                   #callback=call streamresult when a chunk arrives (so every 512 frames)

def streamresult(indata, frames, time, status): #indata=audio samples in this chunk (which is one channel), frames=number of frames in the chunk,                              

    if status:                                  #status reports any issues with the stream, so if an error occurs, the status is printed
       print(status)

    cvolume = float(np.sqrt(np.mean(indata.astype(np.float32) ** 2))) #convert to float first so squaring does not overflow int16 values
                                                                        #calculating the rms gives the overall signal level of a chunk, which gives a general idea of volume level
    
    signal = indata[:, 0].astype(np.float32)    #[:, 0] = : means all rows, 0 means first column. So this takes the audio samples from the first channel of indata
                                                    # and coverts them to NumPys float32 data type.
    pitch = pitch_o(signal)[0]
    confidence = pitch_o.get_confidence()

    if pitch > 0:
        if referenceFreq != 440:
            pitch = adjustPitch(pitch)
        results.enqueue((pitch, cvolume))

def calcCents(pitch):                            #this function calculates the distance the played note is from the closest note 
    nearest = np.round(pitch)
    cents = (pitch - nearest) * 100     #find the difference and convert to cents
    return cents

def freq_up():
    global referenceFreq    #allows referenceFreq to be modified in the funciton
    referenceFreq = GUI.increase_freq(referenceFreq)   #calls increase_freq from GUI.py, which adds1
    GUI.update_freq(referenceFreq)      #updates the displayed freq using the new one

def freq_down():
    global referenceFreq
    referenceFreq = GUI.decrease_freq(referenceFreq)
    GUI.update_freq(referenceFreq)

def freq_reset():
    global referenceFreq
    referenceFreq = 440
    GUI.update_freq(referenceFreq)
 
def main():
    audio_thread = threading.Thread(target=audio_stream, daemon=True)           # create thread so that the streaming can run and continuosly update whilst the code moves on to the gui
    audio_thread.start()                                                        # daemon=true lets the thread exit when the main program exits

    GUI.createGUI()
    dpg.set_item_callback("up_button", freq_up)
    dpg.set_item_callback("down_button", freq_down)
    dpg.set_item_callback("reset_button", freq_reset)
    GUI.update_freq(referenceFreq)

    while dpg.is_dearpygui_running():
        result = results.dequeue()
        
        if result is not None:
            pitch, cvolume = result
            distance = calcCents(pitch)
            print(midi_to_note(pitch), distance, "   ", cvolume)

            GUI.update_note(midi_to_note(pitch), distance)

            angle = GUI.angle
            GUI.update_needle(GUI.centre_x, GUI.centre_y, GUI.length, distance)
            time.sleep(0.03)   

        dpg.render_dearpygui_frame()
        GUI.centre_group("arc", "arc_spacer")
        GUI.centre_group("note", "note_spacer")
        GUI.centre_group("freqGroup", "freq_spacer")
        GUI.centre_group("resetGroup", "reset_spacer")
 
if __name__ == "__main__":
    main()

       

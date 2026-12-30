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
import tuner

 
def main():
    tab_bar, tuner_tab, generator_tab = GUI.createGUI()   #createGUI returns bar the id for the tuner and generator tabs

    dpg.set_item_callback("up_button", tuner.freq_up)
    dpg.set_item_callback("down_button", tuner.freq_down)
    dpg.set_item_callback("reset_button", tuner.freq_reset)

    GUI.update_freq(tuner.referenceFreq)
    tunerstarted = False                
    generatorstarted = False
        
    while dpg.is_dearpygui_running():
        selected_tab = dpg.get_value(tab_bar)

        if selected_tab == tuner_tab:               
            if not tunerstarted:        #starts the tuner when that tab is selected     
                #generator.stop()      
                tuner.start()                       
                tunerstarted = True
                generatorstarted = False
            tuner.update()              



        elif selected_tab == generator_tab:
            if not generatorstarted:        #starts generator when tab is selected
                tuner.stop()
                #generator.start()
                tunerstarted = False
                generatorstarted = True
            print("tab generator")
            #generator.update()
        dpg.render_dearpygui_frame()

    dpg.destroy_context()    
 
if __name__ == "__main__":
    main()

       

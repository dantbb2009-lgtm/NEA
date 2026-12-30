import dearpygui.dearpygui as dpg 
import numpy as np
import time

last_click = 0 

centre_x = 100
centre_y = 105
radius = 100
startAngle = 30
endAngle = 150

length = 100
angle = 90

dpg.create_context()

###################### SET FONT ######################

with dpg.font_registry():
    default_font = dpg.add_font("C:/Windows/Fonts/verdana.ttf", 16) #file path to font i want to use, font size
    larger_font = dpg.add_font("C:/Windows/Fonts/verdana.ttf", 20)
    smaller_font = dpg.add_font("C:/Windows/Fonts/verdana.ttf", 14)

dpg.bind_font(default_font)  #set as default font to use

###################### COLOUR THEMES ###################### 

with dpg.theme() as green_text_theme:                 #These are used to set the colour of text, could also be used for needle colour                                  
    with dpg.theme_component(dpg.mvAll):
        dpg.add_theme_color(
            dpg.mvThemeCol_Text,
            (0, 255, 0, 255)                          #4th number represents opacity.
        )

with dpg.theme() as amber_text_theme:                  
    with dpg.theme_component(dpg.mvAll):
        dpg.add_theme_color(
            dpg.mvThemeCol_Text,
            (255, 191, 0, 255)
        )

with dpg.theme() as red_text_theme:
    with dpg.theme_component(dpg.mvAll):
        dpg.add_theme_color(
            dpg.mvThemeCol_Text,
            (255, 0, 0, 255)
        )

###########################################################


####################### DRAW TUNER ########################

def draw_arc(centre_x, centre_y, radius, startAngle, endAngle):
    points = []     #empty list to store coordinate pairs

    for angle in range(startAngle, endAngle + 1):   #+1 as python exludes upper bound of range
        radians = np.radians(angle) #math import trig funcs are in rads
        x = centre_x + radius * np.cos(radians)
        y = centre_y - radius * np.sin(radians)
        points.append((x, y))       #add values to the points list

    dpg.draw_polyline(points, thickness=3)

def centre_group(groupname, spacername):
    window_width = dpg.get_available_content_region(groupname)[0]
    freq_width = dpg.get_item_rect_size(groupname)[0]
    offset = max(0, (window_width - freq_width) / 2)            #calc offset needed to centre
    dpg.set_item_width(spacername, int(offset))  
    
def draw_needle(centre_x, centre_y, length, angle):
    radians = np.radians(angle)
    x = centre_x + length * np.cos(radians)             #calculate x and y coordinates of the top of the needle along the circumference
    y = centre_y - length * np.sin(radians)             #for every integer angle

    dpg.draw_line(                                      #draws the needle line every time x and y are calculated
        (centre_x, centre_y),
        (x, y),
        thickness = 2,
        tag="needle"
    )

def update_needle(centre_x, centre_y, length, cents):
    angle = 90 - (cents)        #offset the angle of the needle by the number of cents
    radians = np.radians(angle)
    x = centre_x + length * np.cos(radians)
    y = centre_y - length * np.sin(radians)

    dpg.configure_item("needle", p2=(x, y))

###########################################################


####################### DISPLAY N0TE ######################

def display_note():                 #creates the note display, nothing initially displayed
    dpg.add_text(" ", tag="note")
    dpg.bind_item_font("note", larger_font)      #give the note displayed a slightly larger font so easier to read
            
def update_note(note, cents):       #updates the note being displayed and changes it colour based on how far it is from the closest note
    dpg.set_value("note", note)
    if cents < 0 :
        cents = cents * -1     #convert negative values to positive
    if cents <= 5:
        dpg.bind_item_theme("note", green_text_theme)
    if cents > 5 and cents < 20:
        dpg.bind_item_theme("note", amber_text_theme)
    if cents >= 20:
        dpg.bind_item_theme("note", red_text_theme)

###########################################################


####################### REF FREQUENCY #######################

#increase
def increase_freq(freq):
    if freq < 480:
        freq += 1
    return freq

def freq_up_button():
    dpg.add_button(label="+", tag="up_button", width=24)

#decrease
def decrease_freq(freq):
    if freq > 400:
        freq -= 1
    return freq

def freq_down_button():
    dpg.add_button(label="-", tag="down_button", width=24)

#reset
def reset_freq_button():
    dpg.add_button(label="reset", tag="reset_button")
    dpg.add_hover_handler

#display frequency
def display_freq():
    dpg.add_text(" ", tag="frequency")

def update_freq(freq):
    dpg.set_value("frequency", freq)

#tooltips
def add_button_tooltip(text, button):
    with dpg.tooltip(button, delay=0.2, hide_on_activity=True):
        tooltip = dpg.add_text(text)
        dpg.bind_item_font(tooltip, smaller_font)


###########################################################



################ CREATE GUI ################

def createGUI():
    
    dpg.create_viewport(title="NEA Project", width=600, height=400, resizable=False)     #creating the viewport
    dpg.setup_dearpygui()

    dpg.show_viewport()         #display the viewport
 
    with dpg.window(tag="Primary Window"):      #creating the window inside the viewport
        with dpg.tab_bar() as tab_bar:                     #create seperate tabs for the tuner and tab generator
            with dpg.tab(label="Tuner") as tuner_tab:      #stores the ID of the tab in the variable tuner_tab

                with dpg.group(horizontal=True, horizontal_spacing=0):
                    dpg.add_spacer(tag="note_spacer", width=0)
                    display_note()

                with dpg.group(horizontal=True, horizontal_spacing=0):
                    dpg.add_spacer(tag="arc_spacer", width=0)

                    with dpg.drawlist(width=200, height=120, tag="arc"):
                        draw_arc(centre_x, centre_y, radius, startAngle, endAngle)
                        draw_needle(centre_x, centre_y, length, angle)



                with dpg.group(horizontal=True, horizontal_spacing=0):
                    dpg.add_spacer(tag="freq_spacer", width=0)                  #add spacers so its centered
                
                    with dpg.group(horizontal=True, tag="freqGroup"):
                        freq_down_button()
                        add_button_tooltip("Decrease the reference frequency by 1Hz", "down_button")    #add tooltip
                        display_freq()
                        freq_up_button()
                        add_button_tooltip("Increase the reference frequency by 1Hz", "up_button")

                with dpg.group(horizontal=True, horizontal_spacing=0):
                    dpg.add_spacer(tag="reset_spacer")
                    with dpg.group(horizontal=True, tag="resetGroup"):
                        reset_freq_button()
                        add_button_tooltip("Reset the reference frequency to 440Hz", "reset_button")

                    
            with dpg.tab(label="Tab Generator") as generator_tab:
                dpg.add_text("Tab Generator")

                #add tab gen ui here
   
    dpg.set_primary_window("Primary Window", True)  #setting it as the primary window makes it so it always fills the whole viewport

    return tab_bar, tuner_tab, generator_tab        #return all the ID variables so they can be used in main.py
  



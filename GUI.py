import dearpygui.dearpygui as dpg 
import numpy as np

centre_x = 92   
centre_y = 130
radius = 100
startAngle = 30
endAngle = 150

length = 100
angle = 90

dpg.create_context()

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

def centre_arc():
    window_width = dpg.get_item_rect_size("Primary Window")[0]      #find width of primary window
    arc_width = 200                                                 
    offset = max(0, (window_width - arc_width) / 2)                 #calc offset needed to centre
    dpg.set_item_width("arc_spacer", int(offset))                   #assign offset to spacer

def centre_note():
    window_width = dpg.get_item_rect_size("Primary Window")[0]
    note_width = dpg.get_item_rect_size("note")[0]
    offset = max(0, (window_width - note_width) / 2)                 #calc offset needed to centre
    dpg.set_item_width("note_spacer", int(offset))  

def centre_freq():
    window_width = dpg.get_item_rect_size("Primary Window")[0]
    freq_width = dpg.get_item_rect_size("freqGroup")[0]
    offset = max(0, (window_width - freq_width) / 2)            #calc offset needed to centre
    dpg.set_item_width("freq_spacer", int(offset))  
    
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
            
def update_note(note, cents):       #updates the note being displayed and changes it colour based on how far it is from the closest note
    dpg.set_value("note", note)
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
    freq += 1
    return freq

def freq_up_button():
    dpg.add_button(label="+", tag="up_button")

#decrease
def decrease_freq(freq):
    freq -= 1
    return freq

def freq_down_button():
    dpg.add_button(label="-", tag="down_button")

#display frequency
def display_freq():
    dpg.add_text(" ", tag="frequency")

def update_freq(freq):
    dpg.set_value("frequency", freq)

###########################################################



################ CREATE GUI ################

def createGUI():
    
    dpg.create_viewport(title="NEA Project", width=600, height=400, resizable=False)     #creating the viewport
    dpg.setup_dearpygui()

    dpg.show_viewport()         #display the viewport
 
    with dpg.window(tag="Primary Window"):      #creating the window inside the viewport
        with dpg.tab_bar():                     #create seperate tabs for the tuner and tab generator
            with dpg.tab(label="Tuner"):

                with dpg.group(horizontal=True):
                    dpg.add_spacer(tag="note_spacer", width=0)
                    display_note()

                with dpg.group(horizontal=True):
                    dpg.add_spacer(tag="arc_spacer", width=0)

                    with dpg.child_window(width=200, height=200):
                        with dpg.drawlist(width=300, height=150):
                            draw_arc(centre_x, centre_y, radius, startAngle, endAngle)
                            draw_needle(centre_x, centre_y, length, angle)



                with dpg.group(horizontal=True):
                    dpg.add_spacer(tag="freq_spacer", width=0)
                
                    with dpg.group(horizontal=True, tag="freqGroup"):
                        freq_down_button()
                        display_freq()
                        freq_up_button()
                    
            with dpg.tab(label="Tab Generator"):
                dpg.add_text("Tab Generator")

   
    dpg.set_primary_window("Primary Window", True)  #setting it as the primary window makes it so it always fills the whole viewport
    
  



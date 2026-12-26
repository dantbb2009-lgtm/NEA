import dearpygui.dearpygui as dpg 
import numpy as np

centre_x = 92   
centre_y = 130
radius = 100
startAngle = 30
endAngle = 150

length = 100
angle = 90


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
    
def draw_needle(centre_x, centre_y, length, angle):
    radians = np.radians(angle)
    x = centre_x + length * np.cos(radians)             
    y = centre_y - length * np.sin(radians)

    dpg.draw_line(
        (centre_x, centre_y),
        (x, y),
        thickness = 2,
        tag="needle"
    )
    
def update_needle(centre_x, centre_y, length, cents):
    radians = np.radians(angle)
    angle = 90 - (cents)        #offset the angle of the needle by the number of cents
    x = centre_x + length * np.cos(radians)
    y = centre_y - length * np.sin(radians)

    dpg.configure_item("needle", p2=(x, y))

def createGUI():
    dpg.create_context()
    dpg.create_viewport(title="NEA Project", width=600, height=400, resizable=False)     #creating the viewport
    dpg.setup_dearpygui()

    dpg.show_viewport()         #display the viewport
 
    with dpg.window(tag="Primary Window"):      #creating the window inside the viewport
        with dpg.tab_bar():                     #create seperate tabs for the tuner and tab generator
            with dpg.tab(label="Tuner"):
                with dpg.group(horizontal=True):
                    dpg.add_spacer(tag="arc_spacer", width=0)
                    with dpg.child_window(width=200, height=200):
                        with dpg.drawlist(width=300, height=150):
                            draw_arc(centre_x, centre_y, radius, startAngle, endAngle)
                            draw_needle(centre_x, centre_y, length, angle)
            with dpg.tab(label="Tab Generator"):
                dpg.add_text("Tab Generator")

   
    dpg.set_primary_window("Primary Window", True)  #setting it as the primary window makes it so it always fills the whole viewport
    
    while dpg.is_dearpygui_running():
        dpg.render_dearpygui_frame()
        centre_arc()
    dpg.destroy_context()

createGUI()

import dearpygui.dearpygui as dpg 
import math


def draw_arc(centre_x, centre_y, radius, startAngle, endAngle):
    points = []     #empty list to store coordinate pairs

    for angle in range(startAngle, endAngle + 1):   #+1 as python exludes upper bound of range
        radians = math.radians(angle) #math import trig funcs are in rads
        x = centre_x + radius * math.cos(radians)
        y = centre_y - radius * math.sin(radians)
        points.append((x, y))       #add values to the points list

    dpg.draw_polyline(points, thickness=3)

def createGUI():
    dpg.create_context()
    dpg.create_viewport(title="NEA Project", width=600, height=200)     #creating the viewport
    dpg.setup_dearpygui()

    dpg.show_viewport()         #display the viewport
 
    with dpg.window(tag="Primary Window"):      #creating the window inside the viewport
        with dpg.tab_bar():                     #create seperate tabs for the tuner and tab generator
            with dpg.tab(label="Tuner"):
                
                with dpg.drawlist(width=300, height=200):
                    draw_arc(100, 110, 100, 30, 150)

            with dpg.tab(label="Tab Generator"):
                dpg.add_text("Tab Generator")

   
    dpg.set_primary_window("Primary Window", True)  #setting it as the primary window makes it so it always fills the whole viewport
    
    while dpg.is_dearpygui_running():
        dpg.render_dearpygui_frame()

    dpg.destroy_context()

createGUI()

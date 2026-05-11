import tkinter as tk
import random

class VehicleGraphicsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vehicle & Roses Tkinter Demo")
        
        # Setup buttons frame
        btn_frame = tk.Frame(root)
        btn_frame.pack(side=tk.TOP, pady=10)
        
        tk.Button(btn_frame, text="Draw Sedan", width=15, command=self.draw_sedan).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Draw Truck", width=15, command=self.draw_truck).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Draw SUV", width=15, command=self.draw_suv).pack(side=tk.LEFT, padx=10)
        
        # Setup Canvas
        self.canvas_width = 800
        self.canvas_height = 500
        self.canvas = tk.Canvas(root, width=self.canvas_width, height=self.canvas_height, bg="lightskyblue")
        self.canvas.pack()
        
        # Draw the uncrushable flowers immediately upon launching
        self.draw_scenery()
        self.draw_flowers()

    def get_random_scale(self):
        """ Returns a random scale size using the formula: a + u(b - a) """
        a = 0.5  # minimum scale
        b = 1.5  # maximum scale
        u = random.random() # generates a random float between 0.0 and 1.0
        return a + u * (b - a)

    def get_random_color(self):
        """ Generates a random hex color """
        return f"#{random.randint(0, 0xFFFFFF):06x}"

    def draw_scenery(self):
        """ Draws the grass and the road """
        # Draw road (where the cars will go to avoid crushing flowers)
        self.canvas.create_rectangle(0, 300, 800, 420, fill="gray40", outline="gray40")
        # Draw grass at the very bottom for the flowers
        self.canvas.create_rectangle(0, 420, 800, 500, fill="forestgreen", outline="forestgreen")

    def draw_flowers(self):
        """ Draws 6 flowers with randomly generated petal colors """
        x_positions = [100, 220, 340, 460, 580, 700] # Spaced out nicely
        ground_y = 480
        flower_y = 430
        
        for x in x_positions:
            petal_color = self.get_random_color()
            
            # Draw stem
            self.canvas.create_line(x, ground_y, x, flower_y, fill="darkgreen", width=4)
            
            # Draw 4 petals (overlapping ovals)
            self.canvas.create_oval(x-15, flower_y-15, x+5, flower_y+5, fill=petal_color, outline="")
            self.canvas.create_oval(x-5, flower_y-15, x+15, flower_y+5, fill=petal_color, outline="")
            self.canvas.create_oval(x-15, flower_y-5, x+5, flower_y+15, fill=petal_color, outline="")
            self.canvas.create_oval(x-5, flower_y-5, x+15, flower_y+15, fill=petal_color, outline="")
            
            # Draw center of the flower
            self.canvas.create_oval(x-5, flower_y-5, x+5, flower_y+5, fill="yellow", outline="")

    def clear_vehicle(self):
        """ Removes previous vehicle drawings from the canvas """
        self.canvas.delete("vehicle")

    def draw_wheel(self, x, y, radius):
        """ Helper to draw a wheel fitted to the vehicle size """
        # Outer tire
        self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill="black", tags="vehicle")
        # Inner hubcap
        inner_r = radius * 0.5
        self.canvas.create_oval(x - inner_r, y - inner_r, x + inner_r, y + inner_r, fill="gray", tags="vehicle")

    def draw_sedan(self):
        self.clear_vehicle()
        s = self.get_random_scale()
        color = self.get_random_color()
        cx, cy = 400, 350 # Center coordinates on the road
        
        # Sedan body and roof
        self.canvas.create_rectangle(cx - 120*s, cy - 40*s, cx + 120*s, cy, fill=color, tags="vehicle")
        self.canvas.create_polygon(
            cx - 70*s, cy - 40*s, 
            cx - 40*s, cy - 80*s, 
            cx + 40*s, cy - 80*s, 
            cx + 70*s, cy - 40*s, 
            fill=color, outline="black", tags="vehicle"
        )
        # Windows
        self.canvas.create_polygon(cx - 60*s, cy - 40*s, cx - 35*s, cy - 70*s, cx, cy - 70*s, cx, cy - 40*s, fill="lightblue", outline="black", tags="vehicle")
        self.canvas.create_polygon(cx + 60*s, cy - 40*s, cx + 35*s, cy - 70*s, cx, cy - 70*s, cx, cy - 40*s, fill="lightblue", outline="black", tags="vehicle")
        
        # Scaled Wheels
        self.draw_wheel(cx - 70*s, cy, 22*s)
        self.draw_wheel(cx + 70*s, cy, 22*s)

    def draw_truck(self):
        self.clear_vehicle()
        s = self.get_random_scale()
        color = self.get_random_color()
        cx, cy = 400, 350
        
        # Truck Cab and Bed
        self.canvas.create_rectangle(cx + 20*s, cy - 90*s, cx + 100*s, cy, fill=color, tags="vehicle") # Cab
        self.canvas.create_rectangle(cx - 120*s, cy - 40*s, cx + 20*s, cy, fill=color, tags="vehicle") # Bed
        # Window
        self.canvas.create_rectangle(cx + 50*s, cy - 80*s, cx + 90*s, cy - 40*s, fill="lightblue", tags="vehicle")
        
        # Scaled Wheels
        self.draw_wheel(cx - 70*s, cy, 24*s)
        self.draw_wheel(cx + 60*s, cy, 24*s)

    def draw_suv(self):
        self.clear_vehicle()
        s = self.get_random_scale()
        color = self.get_random_color()
        cx, cy = 400, 350
        
        # SUV Body and extended roof
        self.canvas.create_rectangle(cx - 120*s, cy - 45*s, cx + 110*s, cy, fill=color, tags="vehicle") # Lower body
        self.canvas.create_polygon(
            cx - 110*s, cy - 45*s, 
            cx - 110*s, cy - 90*s, 
            cx + 40*s, cy - 90*s, 
            cx + 70*s, cy - 45*s, 
            fill=color, outline="black", tags="vehicle"
        )
        
        # SUV Windows (back, middle, front)
        self.canvas.create_rectangle(cx - 100*s, cy - 80*s, cx - 40*s, cy - 45*s, fill="lightblue", outline="black", tags="vehicle")
        self.canvas.create_rectangle(cx - 30*s, cy - 80*s, cx + 10*s, cy - 45*s, fill="lightblue", outline="black", tags="vehicle")
        self.canvas.create_polygon(cx + 20*s, cy - 80*s, cx + 40*s, cy - 80*s, cx + 60*s, cy - 45*s, cx + 20*s, cy - 45*s, fill="lightblue", outline="black", tags="vehicle")
        
        # Scaled Wheels
        self.draw_wheel(cx - 75*s, cy, 25*s)
        self.draw_wheel(cx + 65*s, cy, 25*s)

def main():
    root = tk.Tk()
    app = VehicleGraphicsApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
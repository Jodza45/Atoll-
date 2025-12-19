import tkinter as tk
import math
import Table

class AtollGUI:
    def __init__(self, table):
        self.table = table
        self.root = tk.Tk()
        self.root.title("Atoll Game")
        
        self.size = 25  # Poluprečnik kružića
        self.canvas_width = 1920
        self.canvas_height = 1080
        
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="white")
        self.canvas.pack()
        
        self.draw_board()
        self.root.mainloop()
 



    def axial_to_pixel(self, q, r):
        # 1. Prvo izračunaj standardne koordinate (pointy-top)
        x = self.size * math.sqrt(3) * (q + r/2)
        y = self.size * (3/2 * r)

    # 2. Definiši ugao rotacije u stepenima (npr. 30, 60, 90...)
    # Da bi dobio pointy-top ili flat-top, obično se rotira za 30 stepeni
        ugao_stepeni = 30 
        ugao_radijani = math.radians(ugao_stepeni)

    # 3. Primeni formulu za rotaciju oko tačke (0,0)
    # x' = x*cos(u) - y*sin(u)
    # y' = x*sin(u) + y*cos(u)
        x_rot = x * math.cos(ugao_radijani) - y * math.sin(ugao_radijani)
        y_rot = x * math.sin(ugao_radijani) + y * math.cos(ugao_radijani)

    # 4. Dodaj centar ekrana da bi tabla bila u sredini prozora
        final_x = self.canvas_width / 2 + x_rot
        final_y = self.canvas_height / 2 + y_rot

        return final_x, final_y
       
        


    def draw_board(self):
        for (q, r), val in self.table.polje.items():
            x, y = self.axial_to_pixel(q, r)

            if val == '?':
                continue
            
            color = "white"
            if val == 'X': color = "green"
            elif val == 'O': color = "red"
            
            self.canvas.create_oval(x-self.size/2, y-self.size/2, x+self.size/2, y+self.size/2, fill=color, outline="gray")
            
            

if __name__ == "__main__":
    n = 6
    
    moja_tabla = Table.Table(n)
    
    gui = AtollGUI(moja_tabla)
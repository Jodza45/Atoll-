import tkinter as tk
import math
import traceback
import Table
from tkinter import messagebox

class AtollGUI:
    def __init__(self, table, game_settings):
        self.table = table
        self.root = tk.Tk()
        self.root.title("Atoll Game")

        self.game_over = False

        #self.current_player = 'X'

        self.game_settings = game_settings
        self.current_player = self.game_settings.get('boja_prvog')
        self.game_mode = self.game_settings.get('mod')
        self.human_player_color = None 
        self.cpu_player_color = None

        if self.game_mode == 1:
            pass
        else:
            prvi_igra = self.game_settings.get('potez')
            boja_prvog = self.game_settings.get('boja_prvog') 
            boja_drugog = 'O' if boja_prvog == 'X' else 'X'
        
            if prvi_igra == 1:
                self.human_player_color = boja_prvog
                self.cpu_player_color = boja_drugog
            else:
                self.human_player_color = boja_drugog
                self.cpu_player_color = boja_prvog


        
        self.size = 25
        self.canvas_width = 1920
        self.canvas_height = 1080
        
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="white")
        self.canvas.pack()
        
        self.canvas.bind("<Button-1>", self.on_click)
        self.draw_board()
        if not self.is_human_turn():
            self.root.after(100, self.computer_move)
        #self.draw_labels()
        self.root.mainloop()

       

    def pixel_to_axial(self, x, y):
        px = x - self.canvas_width / 2
        py = y - self.canvas_height / 2

        q_frac = (2/3 * px) / self.size
        r_frac = (-1/3 * px + math.sqrt(3)/3 * py) / self.size

        q_final = round(q_frac)
        r_final = round(r_frac)

        return q_final, r_final


    def axial_to_pixel(self, q, r):
        x = self.size * math.sqrt(3) * (q + r/2)
        y = self.size * (3/2 * r)

        ugao_stepeni = 30 
        ugao_radijani = math.radians(ugao_stepeni)

        x_rot = x * math.cos(ugao_radijani) - y * math.sin(ugao_radijani)
        y_rot = x * math.sin(ugao_radijani) + y * math.cos(ugao_radijani)

        final_x = self.canvas_width / 2 + x_rot
        final_y = self.canvas_height / 2 + y_rot

        return final_x, final_y
    
    def axial_to_pixel_no_rot(self, q, r):
    
        # Standardne formule bez rotacije
        x = self.size * math.sqrt(3) * (q + r / 2.0)
        y = self.size * (3.0 / 2.0 * r)
        
        # Samo centriramo na platno
        return x + self.canvas_width / 2, y + self.canvas_height / 2
       

    def draw_board(self):
        self.canvas.delete("all")

        for (q, r), val in self.table.polje.items():
            x, y = self.axial_to_pixel(q, r)

            if val == '?':
                continue

            color = "lightgrey"
            if val == 'X': 
                color = "green"
            elif val == 'O': 
                color = "red"
            
            self.canvas.create_oval(x - self.size/2, y - self.size/2, x + self.size/2, y + self.size/2, fill=color, outline="gray")

        self.draw_labels()
        self.draw_row_labels()


    def draw_labels(self):
        granica = self.table.granica
        font_style = ("Arial", 10, "bold")
        offset_y = self.size * 2.5
        offset_x = self.size * 1.8
        offset = 1.5
        
        vidljive_q_koordinate = []
        for q in range(-granica, granica + 1):
            r_top = max(-granica, -q - granica)
            if self.table.polje.get((q, r_top)) != '?':
                vidljive_q_koordinate.append(q)

        prva_vidljiva_q = min(vidljive_q_koordinate)
        poslednja_vidljiva_q = max(vidljive_q_koordinate)

        slova = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        
        _, y_top_ref = self.axial_to_pixel(0, -granica)
        y_gornjih_slova = y_top_ref - offset_y
        _, y_donjih_slova = self.axial_to_pixel(0, granica)
        y_donjih_slova = y_donjih_slova + offset_y

        slovo_indeks = 0
        for q in range(prva_vidljiva_q, poslednja_vidljiva_q + 1):
            x_slova, _ = self.axial_to_pixel(q, 0)
            
            slovo = slova[slovo_indeks]
            
            self.canvas.create_text(x_slova, y_gornjih_slova, text=slovo, font=font_style, fill="black")

            self.canvas.create_text(x_slova, y_donjih_slova, text=slovo, font=font_style, fill="black")
            
            slovo_indeks += 1



    def draw_row_labels(self):
        granica = self.table.granica
        n = self.table.n
        font_style = self.label_font if hasattr(self, 'label_font') else ("Arial", 10)

        offset_left = None
        offset_right = None

        if n == 6:
            offset_left = 7
            offset_right = 2.5
        elif n == 8:
            offset_left = 8.5
            offset_right = 4.8
        else:
            offset_left = 10.4
            offset_right = 6.5


        x_left_ref, _ = self.axial_to_pixel(-granica, 0)
        x_leve_kolone = x_left_ref - self.size * 2.5
        x_right_ref, _ = self.axial_to_pixel(granica, 0)
        x_desne_kolone = x_right_ref + self.size * 2.5

        
        prvi_red_levo = None
        for r in range(-granica, granica + 1):
            for q in range(-granica, granica + 1):
                if self.table.polje.get((q, r)) in ['X', 'O']:
                    ima_levo = False
                    for qq in range(-granica, q):
                        if self.table.polje.get((qq, r)) in ['X', 'O']:
                            ima_levo = True
                            break
                    
                    if not ima_levo:
                        prvi_red_levo = r
                        break
            if prvi_red_levo is not None:
                break

        prvi_red_desno = None
        for r in range(-granica, granica + 1):
            for q in range(granica, -granica - 1, -1):
                if self.table.polje.get((q, r)) in ['X', 'O']:
                    ima_desno = False
                    for qq in range(q + 1, granica + 1):
                        if self.table.polje.get((qq, r)) in ['X', 'O']:
                            ima_desno = True
                            break
                    
                    if not ima_desno:
                        prvi_red_desno = r
                        break
            if prvi_red_desno is not None:
                break


        if prvi_red_levo is not None:
            for i in range(n - 1):
                broj = str(i + 1)
                r = prvi_red_levo + i
                
                _, y_reda = self.axial_to_pixel(0, r)
                y_pomeren = y_reda + self.size * offset_left  
                
                self.canvas.create_text(x_leve_kolone, y_pomeren, text=broj, font=font_style, fill="black")

        if prvi_red_desno is not None:
            for i in range(n - 1):
                broj = str(n + i - 1)
                r = prvi_red_desno + i
                
                _, y_reda = self.axial_to_pixel(0, r)
                y_pomeren = y_reda + self.size * offset_right  

                self.canvas.create_text(x_desne_kolone, y_pomeren, text=broj, font=font_style, fill="black")

    


    @staticmethod
    def define_settings():
        game_settings = {}

        n_stranica = input("Unesite broj stranica za igru, 5 - 7 - 9: ")   #za dimenzije
        n = int(n_stranica)
        while n not in [5, 7, 9]:
            n_stranica = input("Niste uneli odgovarajuci broj stranica, probajte opet!")
            n = int(n_stranica)

        n += 1
        game_settings['n'] = n
            
        game_mode_input = input("Unesite mod igre (1: Player vs Player, 2: Player vs CPU)")  #ko igra
        game_mode = int(game_mode_input)
        while game_mode not in [1, 2]:
            game_mode_input = input("Niste uneli odgovarajuce opcije za igrace")
            game_mode = int(game_mode_input)

        game_settings['mod'] = game_mode
        
        if game_settings['mod'] == 2:                                               #bira ko igra prvi izmedju cpu i igraca
            potez = input("Ko prvi igra, igrac ili CPU? (1: igrac, 2: CPU)")
            potezz = int(potez)
            while potezz not in [1, 2]:
                potez = input("Niste fino uneli (1 ili 2)")
                potezz = int(potez)
            game_settings['potez'] = potezz
        
        boja = input("Prvi igrač bira boju (X za zelenog, O za crvenog): ").upper()  #za boju prvog ko igra
        while boja not in ['X', 'O']:
            boja = input("Niste fino uneli (X ili O)")
        game_settings['boja_prvog'] = boja

        return game_settings
    


    def on_click(self, event):
        if self.game_over:
            return

        if self.is_human_turn():
            q, r = self.pixel_to_axial(event.x, event.y)
            
            if self.table.make_a_move(q, r, self.current_player):
                self.draw_board() 
                
                if self.table.check_winner(self.current_player):
                    self.end_game(self.current_player) 

                else:
                    self.next_turn()

    
    def next_turn(self):                                                        #menja sledeceg na potezu i crta tablu
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
        self.draw_board()

        #provera za kraj igra ide posle    
   
        if not self.is_human_turn():
            self.computer_move()

    
    def end_game(self, winner):
        self.game_over = True 
        
        winner_name = "Zeleni (X)" if winner == 'X' else "Crveni (O)"
        messagebox.showinfo("Kraj igre", f"POBEDNIK JE: {winner_name}!")

        self.root.destroy()

        

    def computer_move(self):
        print("Kompjuter razmišlja...")
        self.root.update()

        dubina = 2

        nova_tabla = self.table.minimax(dubina, self.current_player)

        if nova_tabla is not None:
            self.table = nova_tabla
            
            self.draw_board()

            if self.table.check_winner(self.current_player):
                self.end_game(self.current_player)
            elif self.table.is_full():
                self.end_game(None)
            else:
                self.next_turn()
        else:
            print("Greška: Minimax nije vratio stanje (možda nema poteza?)")
    

    def is_human_turn(self):      #provera da li je covek na potezu, ako nije onda samo poredi trenutnu boju sa 
        if self.game_mode == 1:   #bojom coveka da vidi da li je na potezu covek ili racunar
            return True
    
        return self.current_player == self.human_player_color

             

if __name__ == "__main__":
    game_settings = AtollGUI.define_settings()

    print("\nIzabrana podešavanja:")
    print(game_settings)
    
    n = game_settings['n']
    moja_tabla = Table.Table(n)
    
    gui = AtollGUI(moja_tabla, game_settings)
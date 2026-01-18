import copy

class Table:
    def __init__(self, n):
        self.n = n;
        self.granica = n - 1
        #self.granica = n
        self.islands = []

        self.polje = {}

        self._generate_table()
        self._set_islands()


    def _generate_table(self):                                  #generise tablu
        for q in range(-self.granica, self.granica + 1):
            for r in range(-self.granica, self.granica + 1):
                s = -(q + r)
                if -self.granica <= s <= self.granica:
                    self.polje[(q,r)] = "."


    def get_neighbors(self, q, r):  #pomocna za bfs  II
        moguci = [(q + 1, r),
        (q + 1, r - 1),
        (q, r - 1),
        (q - 1, r),
        (q - 1, r + 1),
        (q, r + 1)]

        konacni = []
        for x in moguci:
            if x in self.polje:
                konacni.append(x)
        
        return konacni
    
                                    # II
    def map_islands(self):          #vadi svako ostrvo iz liste recnika ostrva mape i u dict upisuje kljuc - koordinata i vrednost - ID
        dict = {}                   #kad budemo gledali u BFS da li se susedna koordinata naseg curr_coord poklapa sa nekim ostrvom, 
                                    #samo cemo videti da li se susedna nalazi kao kljuc recnika i uzeti odmah vrednost njegovog ID-ja O(1) 
        for elem in self.islands:
            id_ostrva = elem['id']
            koordinate = elem['polja']

            for x in koordinate:
                dict[x] = id_ostrva

        return dict

                                                   # II
    def filter_player_islands(self, boja_igraca):  #samo filtrira ostrva koja pripadaju zadatom igracu radi manjka pretrazivanja
        lista = []

        for elem in self.islands:
            if elem['boja'] == boja_igraca:
                lista.append(elem)

        return lista

                                                            # II
    def check_winner(self, boja_igraca):                    # BFS za proveru pobednika
        mapa_ostrva = self.map_islands()
        filt_ostrva = self.filter_player_islands(boja_igraca)
        m = len(self.islands)
        uslov = (m // 2) + 1
        # visited = set()
        # queue = list()

        for ostrvo in filt_ostrva:
            ostrvo_id = ostrvo['id']
            # queue.append(ostrvo['polja'])
            # visited.update(ostrvo['polja'])
            queue = list(ostrvo['polja']) 
            visited = set(ostrvo['polja'])

            while len(queue) > 0:
                curr_polje = queue.pop(0)
                q, r = curr_polje

                neighbours = self.get_neighbors(q, r)

                for neighbour in neighbours:
                    if neighbour not in visited and self.polje.get(neighbour) == boja_igraca:
                        visited.add(neighbour)

                        if neighbour in mapa_ostrva:
                            id_pronadjenog = mapa_ostrva[neighbour]
                            

                            if id_pronadjenog != ostrvo_id:
                                razlika = abs(ostrvo_id - id_pronadjenog)
                                
                                put1 = razlika + 1
                                put2 = (m - razlika) + 1

                                najkraci = min(put1, put2)

                                if najkraci >= uslov:
                                    return True
                        else:
                            queue.append(neighbour)
        
        return False



    def _set_islands(self):                                     #setuje polja za ostrva
        q = -self.granica
        r = 0
        pravci = [(1, -1), (1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1)]
        sva_ivicna_polja = []
        

        for qq, rr in pravci:
            for _ in range(self.n - 1):
                sva_ivicna_polja.append((q, r))
                q += qq
                r += rr

        fleg = 0
        ID = 0
        ID_prethodni = None
        prethodna_boja = None
        boja_polja = ''
        current_polja = []
        for i, elem in enumerate(sva_ivicna_polja):
            
            if fleg == self.n - 1:
                fleg = 0
            
            #num = i // o
            if fleg == 0:
                boja_polja = '?'

            elif 0 < fleg < (self.n - 1) / 2:
                boja_polja = 'O'
            
            else:
               boja_polja = 'X'
                

            self.polje[elem] = boja_polja
            fleg += 1


            if boja_polja == '?':
                if current_polja:
                    self.islands.append({'id': ID, 'boja': prethodna_boja, 'polja': current_polja})
                    ID += 1
                current_polja = []
                prethodna_boja = None
                continue


            if boja_polja != prethodna_boja and prethodna_boja is not None and current_polja:
                self.islands.append({'id': ID, 'boja': prethodna_boja, 'polja': current_polja})
                current_polja = []
                ID += 1


            current_polja.append(elem)
            prethodna_boja = boja_polja

        if current_polja:
            self.islands.append({'id': ID, 'boja': prethodna_boja, 'polja': current_polja})


    def if_valid(self, q, r):
        
        #return (q, r) in self.polje and self.polje[(q, r)] == '.'
        
        if (q, r) not in self.polje:
            return False
        if self.polje[(q, r)] == '.':
            return True 
        else:
            return False 
        
    
    def make_a_move(self, q, r, player):
        if self.if_valid(q, r):
            self.polje[(q, r)] = player   #ili je X ili je O
            return True
        else:
            return False  
        
                                # II
    def get_valid_moves(self):  # vraca listu slobodnih polja za igranje
        moguci_potezi = []

        for koord, polje in self.polje.items():
            if polje == ".":
                moguci_potezi.append(koord)

        return moguci_potezi
    
                                            # II
    def get_next_state(self, q, r, player): # nad kopijom table odigrava potez

        nova_tabla = copy.deepcopy(self)

        self.make_a_move(q, r, player)

        return nova_tabla
    
                                                    # II
    def get_all_next_table_states(self, player):    # kombinuje gornje dve funkcije i vraca listu tabli nad kojima je odigran potez
        moguca_stanja = []

        moguci_potezi = self.get_valid_moves()

        for q, r in moguci_potezi:
            nova_tabla = self.get_next_state(q, r, player)
            moguca_stanja.append(nova_tabla)

        return moguca_stanja
class Table:
    def __init__(self, n):
        self.n = n;
        self.granica = n - 1
        #self.granica = n

        self.polje = {}

        self._generate_table()
        self._set_islands()


    def _generate_table(self):                                  #generise tablu
        for q in range(-self.granica, self.granica + 1):
            for r in range(-self.granica, self.granica + 1):
                s = -(q + r)
                if -self.granica <= s <= self.granica:
                    self.polje[(q,r)] = "."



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
        for i, elem in enumerate(sva_ivicna_polja):
            
            if fleg == self.n - 1:
                fleg = 0
            
            #num = i // o
            if fleg == 0:
                self.polje[elem] = '?'
            elif 0 < fleg < (self.n - 1) / 2:
                self.polje[elem] = 'O'
            else:
                self.polje[elem] = 'X'

            fleg += 1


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
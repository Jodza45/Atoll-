class Table:
    def __init__(self, n):
        self.n = n;
        self.granica = n - 1

        self.polje = {}

        self._generate_table()
        self._set_islands()

    # def _generate_table(self):
    #     for q in range(-self.granica, self.granica + 1):
    #         for r in range(-self.granica, self.granica + 1):
    #             s = -(q + r)
    #             if -self.granica <= s <= self.granica:
    #                 self.polje[(q,r)] = "."

    def _generate_table(self):
        for q in range(-self.granica, self.granica + 1):
            for r in range(-self.granica, self.granica + 1):
                s = -(q + r)
                if -self.granica <= s <= self.granica:
                    self.polje[(q,r)] = "."



    def _set_islands(self):
        o = (self.n - 1) // 2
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
                self.polje[elem] = 'X'
            else:
                self.polje[elem] = 'O'

            fleg += 1
            
            
            


    def _show(self):
        zeleni = '\U0001F7E2' 
        crveni = '\U0001F534'
        prazno = '\u26AA'

        #print("          A   B   C   D   E   F   G   H   I")
        print("\n      A B C D E F G H I")

        for r in range(-self.granica, self.granica + 1):
            # 2. Brojevi sa strana (logika za 1-5 i 5-9)
            if r <= 0:
                levo_br = str(r + self.n) if r > -self.n else " "
                desno_br = ""
            else:
                levo_br = " "
                desno_br = str(r + self.n)

            # 3. KLJUČ: Samo jedan razmak po nivou udaljenosti od centra
            indent = " " * abs(r)
            print(f"{levo_br:>3} {indent}", end="")

            # 4. Ispis polja
            for q in range(-self.granica, self.granica + 1):
                if (q, r) in self.polje:
                    val = self.polje[(q, r)]
                    if val == 'X': print(zeleni, end="")
                    elif val == 'O': print(crveni, end="")
                    else: print(prazno, end="")
            
            print(f" {desno_br}")
          
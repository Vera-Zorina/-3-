class Tirungmashine:
    def __init__(self,lenta,price):
        self.lenta=list(lenta)+['=']+[' ']*20
        self.lenta1=list(lenta)+[' ']*20
        self.head=0
        self.N=price
        self.sum=0
        self.state='q0'
    def process(self):
        print(f"лента: {''.join(self.lenta1).strip()}")
        while self.state!='stop':
            symbol=self.lenta[self.head]
            if self.state=='q0':
                if symbol in '125':
                    self.sum+=int(symbol)
                    self.lenta[self.head]=' '
                    self.head+=1
                elif symbol=='=':
                    self.state='q1'
                else:
                    self.state='stop'
            elif self.state=='q1':
                self.lenta[self.head]=' '
                self.head+=1
                if self.sum>=self.N:
                    self.lenta[self.head]='Y'
                    self.lenta[self.head+1]='E'
                    self.lenta[self.head+2]='S'
                    sdacha=self.sum-self.N
                else:
                    self.lenta[self.head]='N'
                    self.lenta[self.head+1]='O'
                self.state='stop'
        print(f"конечное состояние {''.join(self.lenta).strip()}")
        print(f"Внесенная сумма:{self.sum} Сдача: {max(self.sum-self.N,0)}")
Tirungmashine("125",5).process()
Tirungmashine("12",10).process()
Tirungmashine("5",3).process()

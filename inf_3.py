class MooreMashine:
    money={1,2,5}
    def __init__(self, price):
        self.N=price
        self.S=0
        self.state="Waiting"
    def get_output(self):
        if self.state=="Waiting":
            return "Ожидание"
        elif self.state=="Vidacha":
            return "Выдача товара"
        elif self.state=="Sdacha":
            return "Выдача сдачи"
    def coin(self,X):
        if X not in money:
            print("недопустимый номинал!")
            return
        if self.state=="Waiting":
            if self.S+X<self.N:
                self.S += X
            else:
                self.S+=X
                self.state="Vidacha"
            print(f"текущая сумма: {self.S}")
    def complete(self):
        if self.state=="Vidacha":
            self.S-=self.N
            print("выдан товар")
            if self.S==0:
                self.state="Waiting"
            else:
                self.state="Sdacha"
        else:
            print(f"выдана сдача:{self.S}")
            self.S=0
            self.state="Waiting"
mashine=MooreMashine(7)
mashine.coin(5)
print("Текущее состояние: ",mashine.get_output())
mashine.coin(5)
print("Текущее состояние: ",mashine.get_output())
mashine.complete()
print("Текущее состояние: ",mashine.get_output())
mashine.complete()
print("Текущее состояние: ",mashine.get_output())

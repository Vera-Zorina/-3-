class MelyMashine:
    money={1,2,5}
    def __init__(self,price):
        self.N=price
        self.S=0
        self.state="Waiting"
    def deistv(self,X):
        if X not in money:
            print("Недопустимый номинал!")
            return
        deistv=""
        if self.state=="Waiting":
            if self.S+X<self.N:
                self.S+=X
                deistv="Ожидание"
            else:
                self.S+=X
                self.state="Vidacha"
                deistv="Выдача"
        elif self.state=="Vidacha":
            self.S-=self.N
            if self.S==0:
                self.state="Waiting"
                deistv="товар выдан"
            else:
                self.state="Sdacha"
                deistv=f"выдан товар, сдача {self.S}"
        elif self.state=="Sdacha":
            deistv=f"выдана сдача:{self.S}"
            self.S=0
            self.state="Waiting"
        return deistv
mashine = MelyMashine(10)
print("Вход 5:", mashine.deistv(5))
print("Вход 10:", mashine.deistv(10))
print("Вход 'Готово':", mashine.deistv("Готово"))
print("Вход 'Готово':", mashine.deistv("Готово"))

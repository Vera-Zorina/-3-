import time
class MooreMashine:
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
        if self.state=="Waiting":
            if self.S+X<self.N:
                self.S += X
            else:
                self.S+=X
                self.state="Vidacha"
    def complete(self):
        if self.state=="Vidacha":
            self.S-=self.N
            if self.S==0:
                self.state="Waiting"
            else:
                self.state="Sdacha"
        else:
            self.S=0
            self.state="Waiting"
class MelyMashine:
    def __init__(self,price):
        self.N=price
        self.S=0
        self.state="Waiting"
    def deistv(self,X):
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

def run_test(mashinetype,iterations=10000):
    if mashinetype == "Moore":
        mashine = MooreMashine(5)
    else:
        mashine = MelyMashine(5)
    start = time.perf_counter()
    for _ in range(iterations):
        if mashinetype == "Moore":
            mashine.coin(2)
            output = mashine.get_output()
            if output == "Выдача товара" or  output == "Выдача сдачи" :
                mashine.complete()
        else:
            output = mashine.deistv(2)

    end = time.perf_counter()
    return end - start
moore_time = run_test("Moore")
mealy_time = run_test("Mealy")
print(f"Время выполнения автомата Мура: {moore_time:.5f} сек.")
print(f"Время выполнения автомата Мили: {mealy_time:.5f} сек.")







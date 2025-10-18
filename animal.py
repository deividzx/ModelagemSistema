class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def comer(self):
        print(f"{self.nome} está comendo.")

    def dormir(self):
        print(f"{self.nome} está dormindo.")

    def fazer_som(self):
        print(f"{self.nome} faz um som.")

class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca

    def fazer_som(self):
        print(f"{self.nome} late: Au au!")

    def buscar(self):
        print(f"{self.nome} está buscando a bolinha.")

    def sentar(self):
        print(f"{self.nome} sentou.")

class Gato(Animal):
    def __init__(self, nome, idade, cor_pelo):
        super().__init__(nome, idade)
        self.cor_pelo = cor_pelo

    def fazer_som(self):
        print(f"{self.nome} mia: Miau!")

    def arranhar(self):
        print(f"{self.nome} está arranhando.")

    def ronronar(self):
        print(f"{self.nome} está ronronando.")
    

cachorro1 = Cachorro("Rex", 3, "Labrador")
gato1 = Gato("Mingau", 2, "Branco")

cachorro1.comer()
cachorro1.fazer_som()
cachorro1.buscar()

gato1.dormir()
gato1.fazer_som()
gato1.ronronar()
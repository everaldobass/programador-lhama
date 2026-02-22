class MinhaClasse:
    def __init__(self, elem):
        print("Construtor")
        
        self.atributo_1 = "Meu atributo"
        self.atributo_2 = elem
        

    def metodo(self): 
        print(self.atributo_1)
   
        print("Minha Classe")
        return "Olá mundo!"

minha_classe = MinhaClasse(123)
minha_classe.metodo()
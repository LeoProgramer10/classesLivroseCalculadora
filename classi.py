class carros:
    def __init__(self,modelo,cor,ano):
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
    
    def informacoes(self):
        print(f"modelo:{self.modelo}\ncor:{self.cor}ano:{self.ano}")
        
        
carro1 = carros("chevrolet","prata",2025)
carro2 =carros("fiat","cinza",2001)

carro1.informacoes()
carro2.informacoes()


        
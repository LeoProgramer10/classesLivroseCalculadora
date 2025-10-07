class Calculadora:
    def somar(self, a,b):
        return a + b
    
    def subtrair(self, a , b):
        return a - b

calc = Calculadora()

print("Soma de 5 com 10:", calc.somar(5,10),"\n")
print("Subtração de 7 com 3:", calc.subtrair(7,3),"\n")
class Numero:
    def __init__(self, numero):
        self.numero = numero  # Fixed: was using - instead of =
        
    def evaluarNumero(self):
        if self.numero % 2 != 0:  # Fixed: was using self.Número
            print("El Número es Impar")
            if self.numero == 7:
                print("El Número ingresado es Comodin")
        else:
            print("El Número es Par")
            if self.numero == 10:
                print("El Número ingresado es un Comodin")
                    
    def sumar(self, numero_a_sumar):
        return self.numero + numero_a_sumar
      
    @staticmethod  # Added decorator
    def main():
        try:
            valor_ingresado = int(input("Ingrese un Número: "))  # Fixed capitalization
            numero_obj = Numero(valor_ingresado)  # Fixed: was using - instead of =
                           
            numero_obj.evaluarNumero()  # Fixed: was calling evaluar()
            
            suma = numero_obj.sumar(2)
            print(f"La Suma es: {suma}")  # Fixed indentation
            
        except ValueError:
            print("Por favor ingrese un número válido")

# To run the program
if __name__ == "__main__":
    Numero.main()

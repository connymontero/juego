class Personaje: 
    #Todo objeto Personaje que se cree a partir de esta clase tendrá nombre, nivel y salud. (abstracion)
    def __init__(self,nombre: str,nivel: int = 1 ,salud:int= 100): 
    #init es el contructor
    #instrucciones int y str no son obligatorias pero facilita la lectura
    # definimos los atributos privados del diagrama 
    #boble guion bajo para definirlo como privado (no se puede modificar fuera de esta)
        self.__nombre = nombre
        self.__nivel= nivel
        self.__salud = salud 
    
    
    def getNombre(self)-> str:
        return self.__nombre
    def setNombre(self, nom: str)-> None:
        self.__nombre = nom

    def getNivel(self)-> int:
        return self.__nivel
    def setNivel(self, niv: int)-> None:
        self.__nivel = niv 

    def getSalud(self)-> int:
        return self.__salud
    def setSalud(self, salu: int)-> None:
        self.__salud = salu
    #getter y setter se utilizan para acceder los atributos privados de forma controlada 
    #gtter obtiene el valor
    #setter lo modifica 
    def recibirDaño(self, cantidad: int) -> None:
        self.__salud -= cantidad
        if self.__salud < 0:
            self.__salud = 0

        print(f"[DAÑO] {self.__nombre} recibe {cantidad} de daño.")
        print(f"[SALUD] Salud actual: {self.__salud}")    
    #no se define en el diagrama pero por logica la salud no deberia ser un numero menor a 0         
    def atacar(self, enemigo: "Personaje") -> None:
        pass        
        print(f"[ATAQUE] {self.__nombre} realiza un ataque básico.")
    def defender(self) -> None:
        pass
    
    def curar (self, personaje: "Personaje") -> None:
        pass
    #metodos vacios para agregar polimorfismo 

    def __str__(self) :
        return f"=== Personaje === \nnombre: {self.__nombre}\nnivel: {self.__nivel}\nsalud: {self.__salud}"
    #Este método define cómo se imprime el objeto cuando usas print()
    #{} con las llaves agregaos valores y se podra ver mas limpio y ordenado  con el f-string

#p1 = Personaje("juanita")   
#p2 = Personaje("amorcito") 
#print(p1)
from item import Item
class Inventario:

    def __init__(self, items: list[Item]):
        self.__items = items


#ahora permite compocision real 
    def getItems(self) -> list[Item]:
        return self.__items
    def setItems(self, items: list[Item]) -> None:
        self.__items = items


    def agregarItem(self, item: Item) -> None:
        self.__items.append(item)
    #append lo agrega al final de la lista 
    def eliminarItem(self, item: Item) -> None:
        if item in self.__items:
            self.__items.remove(item)
        else:
            ValueError("El item no existe en el inventario")    
    #remove lo elimina 
    def contieneItem(self, item: Item) -> bool:
        return item in self.__items
        
    def __str__(self) -> str:
        #definimos contructor srt para que se muestre asi 
        if not self.__items: # ==0
            #verificamos si el inventario esta vacio 
            return ("Inventario vacío")

        resultado = "Inventario:\n"
        for item in self.__items: resultado += f"- {item.getNombre()}\n"
        #agregamos un valor y lo entregamos como resultado
        return (resultado)
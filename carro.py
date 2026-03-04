class Carro:
    def __init__(self, placa, marca, color):
        self.placa = placa
        self.marca = marca
        self.color = color
        
        
# metoso de encapsulamiento
    def get_placa(self):
        return self.placa

    def set_placa_nueva (self,placa_nueva):
        self.placa = placa_nueva

    def get_color(self):
        return self.color

    def set_color_nuevo(self,color_nuevo):
        self.color=color_nuevo

    def get_marca(self):
        return self.marca
        
    def set_marca_nueva(self,marca_nueva):
        self.marca = marca_nueva

# metos que se muestran en pantalla

    def mostrar_info(self):
        print()
        print("datos_coche")
        print(f"placa:{self.placa}") 
        print(f"color:{self.color}")  
        print(f"marca:{self.marca}") 
                    

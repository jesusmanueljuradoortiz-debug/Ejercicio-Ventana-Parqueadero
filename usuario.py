class Usuario:
    def __init__(self, nombre, cedula, tipo_usuario):
        self.nombre = nombre
        self.cedula = cedula
        self.tipo_usuario = tipo_usuario

    def get_cedula(self):
        return self.cedula

    def set_cedula(self,nueva_cedula):
        self.cedula = nueva_cedula

    def get_nombre_usuario(self):
        return self.nombre

    def set_nombre_usuario (self,nombre_usuario_nuevo):
        self.nombre = nombre_usuario_nuevo

    def get_tipo_usuario(self):
        return self.tipo_usuario

    def set_nuevo_tipo_usuario(self,nuevo_tipo_usuario):
        self.tipo_usuario = nuevo_tipo_usuario

    def mostrar_info(self):
        print("informacion de cliente")
        print(f"id: {self.ID}")
        print(f"nombre_usuario: {self.nombre_usuario}") 
        print(f"tipo_usuario: {self.tipo_usuario}")           


        
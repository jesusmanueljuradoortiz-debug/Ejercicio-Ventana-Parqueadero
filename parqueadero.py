class Parqueadero:
    def __init__(self, puesto, fecha_entrada, hora_entrada):
        self.puesto = puesto
        self.fecha_entrada = fecha_entrada
        self.hora_entrada = hora_entrada
        self.hora_salida = "Pendiente"
        self.estado = "Activo"

    def registrar_salida(self, hora_salida):
        self.hora_salida = hora_salida
        self.estado = "Finalizado"

    def get_puesto(self):
        return self.puesto

    def set_nuevo_puesto(self, nuevo_puesto):
        self.puesto = nuevo_puesto

    # metodos de encapsulamiento
    def get_fecha(self):
        return self.fecha_entrada

    def set_fecha_nueva(self, fecha_nueva):
        self.fecha_entrada = fecha_nueva

    def get_entrada_hora(self):
        return self.hora_entrada

    def set_entrada_hora_nueva(self, entrada_hora_nueva):
        self.hora_entrada = entrada_hora_nueva

    def get_salida_hora(self):
        return self.hora_salida

    def set_salida_hora_nueva(self, salida_hora_nueva):
        self.hora_salida = salida_hora_nueva

    def get_estado(self):
        return self.estado

    def set_estado_nuevo(self, estado_nuevo):
        self.estado = estado_nuevo

    # metodos que se muestran en pantalla
    def mostrar_info(self):
        print()
        print("Datos del parqueadero")
        print(f"puesto: {self.puesto}")
        print(f"fecha entrada: {self.fecha_entrada}")
        print(f"hora entrada: {self.hora_entrada}")
        print(f"hora salida: {self.hora_salida}")
        print(f"estado: {self.estado}")


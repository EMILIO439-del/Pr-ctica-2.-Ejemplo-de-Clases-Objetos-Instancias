class Cliente:
    def __init__(self, idcliente, nombre, rfc, telefono, presupuesto):
        self.idcliente = idcliente
        self.nombre = nombre
        self.rfc = rfc
        self.telefono = telefono
        self.presupuesto = presupuesto

    def consultar_historial(self):
        print(f"Consultando historial del cliente {self.nombre}.")

    def probar_auto(self):
        print(f"{self.nombre} está probando un auto.")


mi_cliente = Cliente(1, "Juan Pérez", "JUAP123456", "4771234567", 50000)
mi_cliente.consultar_historial()
mi_cliente.probar_auto()
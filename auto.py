class Auto:
    def __init__(self, numero_puertas, tipo_transmision, capacidad_pasajeros, tiene_aire, tiene_quemacocos):
        self.numero_puertas = numero_puertas
        self.tipo_transmision = tipo_transmision
        self.capacidad_pasajeros = capacidad_pasajeros
        self.tiene_aire = tiene_aire
        self.tiene_quemacocos = tiene_quemacocos

    def contar_puertas(self):
        print(f"El auto tiene {self.numero_puertas} puertas.")

    def configurar_auto(self, nuevo_transmision, nuevo_aire, nuevo_quemacocos):
        self.tipo_transmision = nuevo_transmision
        self.tiene_aire = nuevo_aire
        self.tiene_quemacocos = nuevo_quemacocos
        print(f"El auto ha sido configurado con transmisión {self.tipo_transmision}, "
              f"aire acondicionado {'sí' if self.tiene_aire else 'no'}, "
              f"y quemacocos {'sí' if self.tiene_quemacocos else 'no'}.")


mi_auto = Auto(4, "Manual", 5, True, False)


mi_auto.contar_puertas()
mi_auto.configurar_auto("Automática", True, True)
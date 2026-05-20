class Camion:
    def __init__(self, capacidad_carga, numero_ejes, tipo_combustible, longitud, num_llantas):
        self.capacidad_carga = capacidad_carga
        self.numero_ejes = numero_ejes
        self.tipo_combustible = tipo_combustible
        self.longitud = longitud
        self.num_llantas = num_llantas

    def verificar_carga(self):
        print(f"El camión tiene una capacidad de carga de {self.capacidad_carga} toneladas.")

    def configurar_camion(self, nueva_carga, nuevo_combustible, nueva_longitud):
        self.capacidad_carga = nueva_carga
        self.tipo_combustible = nuevo_combustible
        self.longitud = nueva_longitud
        print(f"El camión ha sido configurado con una capacidad de carga de {self.capacidad_carga} toneladas, "
              f"combustible {self.tipo_combustible}, y una longitud de {self.longitud} metros.")



mi_camion = Camion(10, 2, "Diesel", 12, 6)


mi_camion.verificar_carga()
mi_camion.configurar_camion(15, "Gasolina", 14)
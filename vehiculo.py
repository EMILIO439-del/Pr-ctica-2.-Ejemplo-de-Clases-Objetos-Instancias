class Vehiculo:
    def __init__(self, idvehiculo, marca, modelo, año, precio, estado):
        self.idvehiculo = idvehiculo
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.precio = precio
        self.estado = estado

    def actualizar_disponibilidad(self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"El estado del vehículo {self.marca} {self.modelo} ha sido actualizado a {self.estado}.")

    def calcular_precio_venta(self, descuento):
        precio_venta = self.precio - (self.precio * descuento / 100)
        print(f"El precio de venta del vehículo {self.marca} {self.modelo} es {precio_venta}.")
        return precio_venta


mi_vehiculo = Vehiculo(1, "Toyota", "Corolla", 2020, 250000, "Disponible")
mi_vehiculo.actualizar_disponibilidad("No disponible")
mi_vehiculo.calcular_precio_venta(10)
class Moto:
    def __init__(self, cilindraje, tipo_cadena, arranque, estilo, tipo_bateria):
        self.cilindraje = cilindraje
        self.tipo_cadena = tipo_cadena
        self.arranque = arranque
        self.estilo = estilo
        self.tipo_bateria = tipo_bateria

    def checar_cadena(self):
        print(f"La cadena de tipo {self.tipo_cadena} está en buen estado.")

    def aumentar_cilindraje(self, aumento):
        self.cilindraje += aumento
        print(f"El cilindraje ahora es de {self.cilindraje} cc.")


mi_moto = Moto(150, "O-ring", "Eléctrico", "Deportiva", "Litio")
mi_moto.checar_cadena()
mi_moto.aumentar_cilindraje(50)
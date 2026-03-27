
class Rol:
    def __init__(self, id=None, tipo="", activo=True):
        self.id = id
        self.tipo = tipo
        self.activo = activo

    def __str__(self):
        return f"Rol: {self.tipo}"
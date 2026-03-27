
class Usuario:
    def __init__(self, id=None, nombre="", correo="", password_hash="", rol=None, activo=True):
        self.id = id
        self.nombre = nombre
        self.correo = correo
        self.password_hash = password_hash
        self.rol = rol
        self.activo = activo

    # lógica de negocio
    def es_admin(self):
        return self.rol and self.rol.nombre == "ADMIN"
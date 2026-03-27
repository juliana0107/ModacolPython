from django.contrib.auth.hashers import make_password
from core.domain.models.usuario import Usuario

class UsuarioUseCase:
    def __init__(self, usuario_repo, rol_repo):
        # Inyección de dependencias (Puertos)
        self.usuario_repo = usuario_repo
        self.rol_repo = rol_repo

    def crear_usuario(self, nombre, correo, password, rol_id):
        if not password:
            raise ValueError("La contraseña es obligatoria")

        # 1. Validar el Rol usando el puerto de Rol
        rol = self.rol_repo.find_by_id(rol_id)
        if not rol:
            raise Exception("Rol no encontrado")

        # 2. Encriptar contraseña (equivalente a passwordEncoder.encode)
        password_hash = make_password(password)

        # 3. Crear objeto de dominio
        nuevo_usuario = Usuario(
            nombre=nombre,
            correo=correo,
            password_hash=password_hash,
            rol=rol
        )

        # 4. Guardar a través del puerto
        return self.usuario_repo.save(nuevo_usuario)

    def listar_usuarios(self):
        return self.usuario_repo.find_all_active()

    def obtener_por_id(self, user_id):
        usuario = self.usuario_repo.find_by_id(user_id)
        if not usuario:
            raise Exception("Usuario no encontrado")
        return usuario

    def eliminar_logico(self, user_id):
        usuario = self.obtener_por_id(user_id)
        usuario.activo = False
        self.usuario_repo.save(usuario)
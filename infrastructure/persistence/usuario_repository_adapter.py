from core.domain.ports.usuario_repository import UsuarioRepositoryPort
from core.domain.models.usuario import Usuario
from .models import UsuarioModel, RolModel


class UsuarioRepositoryAdapter(UsuarioRepositoryPort):

    def save(self, usuario: Usuario) -> Usuario:
        # Busca el Rol en la DB de Django
        rol_db = RolModel.objects.get(id=usuario.rol.id)

        # Mapeo del Objeto de Dominio al Modelo de Django
        usuario_db, created = UsuarioModel.objects.update_or_create(
            id=usuario.id,
            defaults={
                'nombre': usuario.nombre,
                'correo': usuario.correo,
                'password_hash': usuario.password_hash,
                'rol': rol_db,
                'activo': usuario.activo
            }
        )

        # Devuelve el objeto convertido de vuelta a Dominio
        usuario.id = usuario_db.id
        return usuario

    def find_by_email(self, correo: str) -> Usuario:
        try:
            u = UsuarioModel.objects.get(correo=correo)
            return Usuario(id=u.id, nombre=u.nombre, correo=u.correo, rol=u.rol, activo=u.activo)
        except UsuarioModel.DoesNotExist:
            return None

    def filtrar(self, nombre=None, correo=None, rol_id=None):
        queryset = UsuarioModel.objects.all()
        if nombre:
            queryset = queryset.filter(nombre__icontains=nombre)
        if correo:
            queryset = queryset.filter(correo__icontains=correo)
        if rol_id:
            queryset = queryset.filter(rol_id=rol_id)
        return [self._map_to_domain(u) for u in queryset]
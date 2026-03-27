from django.db import models

# RolModel
class RolModel(models.Model):
    id = models.BigAutoField(primary_key=True)
    tipo = models.CharField(max_length=50)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'roles'  # @Table(name = "roles")

    def __str__(self):
        return self.tipo

# UsuarioModel
class UsuarioModel(models.Model):
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(max_length=100, unique=True)
    password_hash = models.CharField(max_length=200)

    # Aquí conectamos con RolModel
    rol = models.ForeignKey(
        RolModel,
        on_delete=models.PROTECT,
        related_name='usuarios'
    )

    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'usuarios'
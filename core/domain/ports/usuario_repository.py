from abc import ABC, abstractmethod
from typing import List, Optional
from ..models.usuario import Usuario


class UsuarioRepositoryPort(ABC):

    @abstractmethod
    def save(self, usuario: Usuario) -> Usuario:
        """Equivalente al .save() de JpaRepository"""
        pass

    @abstractmethod
    def find_by_email(self, correo: str) -> Optional[Usuario]:
        """Equivalente a findByCorreo(String correo)"""
        pass

    @abstractmethod
    def find_all_active(self) -> List[Usuario]:
        """Equivalente a buscar usuarios donde activo = true"""
        pass
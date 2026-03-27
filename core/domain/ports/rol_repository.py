from abc import ABC, abstractmethod
from ..models.rol import Rol


class RolRepositoryPort(ABC):

    @abstractmethod
    def find_by_id(self, id: int) -> Rol:
        pass

    @abstractmethod
    def get_all(self):
        pass
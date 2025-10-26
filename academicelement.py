from abc import ABC, abstractmethod

class AcademicElement(ABC):
    """Classe abstraite de base pour les éléments académiques."""

    def __init__(self, name, title):
        self.name = name
        self.title = title
        self._WEEKS = 15
        self.coef = 0
        self.credit = 0
        self.hours_lecture = 0
        self.hours_td = 0
        self.hours_tp = 0

    @abstractmethod
    def calculate_average(self):
        """Méthode abstraite à implémenter dans les sous-classes."""
        pass

    @abstractmethod
    def calculate_credits(self):
        """Méthode abstraite à implémenter dans les sous-classes."""
        pass

from academicelement import AcademicElement

class Semester(AcademicElement):
    """Représente un semestre contenant plusieurs unités d’enseignement."""

    def __init__(self, name, title, units=None):
        super().__init__(name, title)
        self._units = units if units else []

    def add_unit(self, unit):
        self._units.append(unit)

    def calculate_average(self):
        if not self._units:
            return 0
        total = sum(u.calculate_average() * u.coef for u in self._units)
        coef_sum = sum(u.coef for u in self._units)
        return total / coef_sum

    def calculate_credits(self):
        if not self._units:
            return 0
        avg = self.calculate_average()
        if avg >= 10:
            return sum(u.credit for u in self._units)
        else:
            return sum(u.calculate_credits() for u in self._units)

class Component:
    """Base class for all electronic components."""
    def get_unit(self):
        pass

class Resistor(Component):
    def get_unit(self):
        return "Ohms"

class Capacitor(Component):
    def get_unit(self):
        return "Farads"

class ComponentFactory:
    """Factory class to generate components based on user input."""
    @staticmethod
    def create_component(component_type):
        if component_type.lower() == "resistor":
            return Resistor()
        elif component_type.lower() == "capacitor":
            return Capacitor()
        else:
            raise ValueError("Component not recognized in inventory.")
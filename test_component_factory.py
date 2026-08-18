import unittest
from component_factory import ComponentFactory, Resistor, Capacitor

class TestComponentFactory(unittest.TestCase):
    
    # test case 1:
    def test_standard_creation(self):
        comp = ComponentFactory.create_component("resistor")
        self.assertIsInstance(comp, Resistor)
        self.assertEqual(comp.get_unit(), "Ohms")

    # test case 2:
    def test_case_insensitivity(self):
        comp = ComponentFactory.create_component("cApAciTor")
        self.assertIsInstance(comp, Capacitor)
        self.assertEqual(comp.get_unit(), "Farads")

    # test case 3:
    def test_unsupported_component_error(self):
        with self.assertRaises(ValueError):
            ComponentFactory.create_component("inductor")

if __name__ == '__main__':
    unittest.main()
from component_factory import ComponentFactory

print("Lab Activity 4: Factory Pattern Test Runs\n")

#test run 1:
print("--- Test Run 1: Standard Input ---")
comp1 = ComponentFactory.create_component("resistor")
print(f"Created: {type(comp1).__name__} | Unit: {comp1.get_unit()}")

#test run 2:
print("\n--- Test Run 2: Messy Input ---")
comp2 = ComponentFactory.create_component("cApAciTor")
print(f"Created: {type(comp2).__name__} | Unit: {comp2.get_unit()}")

#test run 3:
print("\n--- Test Run 3: Invalid Input ---")
try:
    comp3 = ComponentFactory.create_component("inductor")
except ValueError as error:
    print(f"Error caught safely: {error}")
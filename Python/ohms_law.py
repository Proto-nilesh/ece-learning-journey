# Ohm's Law Calculator

voltage = float(input("Enter voltage (V): "))
resistance = float(input("Enter resistance (Ohms): "))

if resistance > 0:
    current = voltage / resistance
    print(f"Current = {current:.4f} A")
else:
    print("Resistance must be positive.")

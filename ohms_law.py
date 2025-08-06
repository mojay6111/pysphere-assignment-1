# Ohm's Law Calculator: V = I * R

# Get user input for current (I) in amperes
current = float(input("Enter the current (I) in amperes: "))

# Get user input for resistance (R) in ohms
resistance = float(input("Enter the resistance (R) in ohms: "))

# Calculate voltage (V)
voltage = current * resistance

# Print the result
print(f"Voltage (V) = {voltage} volts")
def convert_temperature():
    print("---Temperature conversion Program ---")
   
    try:
        temp_value = float(input("Enter the temperature value:"))
        unit = (
            input(
                "Is the temperature in Celsius or Fahrenheit? (Enter C/F):"
            )
            .strip()
            .upper()
        )
        if unit == "C":
            converted = (temp_value*9/5) + 32
            print(f"{temp_value}°C is equal to: {converted:.2f}°F")
        elif unit == "F":
             converted = (temp_value -32) * 5/9
             print(f"{temp_value}°F is equal to: {converted:.2f}°C")
        else:
            print("Invalid unit! Please enter only 'C' or 'F'.")
    except ValueError:
        print("Please enter a valid numeric values for the temperature.")

convert_temperature()

                    

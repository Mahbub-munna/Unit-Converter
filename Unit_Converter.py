def unit_converter():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometer → Mile")
        print("2. Mile → Kilometer")
        print("3. Celsius → Fahrenheit")
        print("4. Fahrenheit → Celsius")
        print("5. Kilogram → Pound")
        print("6. Pound → Kilogram")
        print("7. Exit")

        choice = input("Choose an option (1-7): ")

        if choice == "7":
            print("Exiting Unit Converter. Goodbye!")
            break

        value = float(input("Enter value to convert: "))

        if choice == "1":
            print(f"{value} km = {value * 0.621371:.2f} miles")
        elif choice == "2":
            print(f"{value} miles = {value * 1.60934:.2f} km")
        elif choice == "3":
            print(f"{value}°C = {(value * 9/5) + 32:.2f}°F")
        elif choice == "4":
            print(f"{value}°F = {(value - 32) * 5/9:.2f}°C")
        elif choice == "5":
            print(f"{value} kg = {value * 2.20462:.2f} lbs")
        elif choice == "6":
            print(f"{value} lbs = {value * 0.453592:.2f} kg")
        else:
            print("Invalid choice. Please try again.")

unit_converter()

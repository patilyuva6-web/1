
print("===== VEHICLE PARKING SYSTEM =====")

vehicle = input("Enter vehicle type (two-wheeler/four-wheeler/heavy): ").lower()

hours = int(input("Enter parking duration in hours: "))

if vehicle == "two-wheeler":
    rate = 20
elif vehicle == "four-wheeler":
    rate = 50
elif vehicle == "heavy":
    rate = 100
else:
    print("Invalid vehicle type")
    exit()

total = rate * hours

print("\n----- PARKING BILL -----")
print("Vehicle Type:", vehicle)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", total)

import sys

if len(sys.argv) == 4:
    area = sys.argv[1]
    total = int(sys.argv[2])
    occupied = int(sys.argv[3])
else:
    area = input("Enter Parking Area Name: ")
    total = int(input("Enter Total Parking Slots: "))
    occupied = int(input("Enter Occupied Slots: "))

available = total - occupied

print("\nParking Details")
print("----------------")
print("Area:", area)
print("Total Slots:", total)
print("Occupied Slots:", occupied)
print("Available Slots:", available)

if available >= 20:
    print("Status: Plenty of Space")
elif 5 <= available <= 19:
    print("Status: Limited Space")
else:
    print("Status: Parking Full")

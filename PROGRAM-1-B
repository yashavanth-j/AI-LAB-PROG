
rooms = {"A": "Dirty", "B": "Dirty"}
location = "A"

print("Initial State:", rooms)

while "Dirty" in rooms.values():
    print("Current Location:", location)

    if rooms[location] == "Dirty":
        print("Cleaning Room", location)
        rooms[location] = "Clean"
    else:
        location = "B" if location == "A" else "A"
        print("Moving to Room", location)

print("Final State:", rooms)
print("Both rooms are clean!")

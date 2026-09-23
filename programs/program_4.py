def reflex_action(room, dirty):
    if dirty:
        return "SUCK"
    return "RIGHT" if room == "A" else "LEFT"


def run_vacuum(rooms, location):
    while any(rooms.values()):
        dirty = rooms[location]
        action = reflex_action(location, dirty)
        state = "Dirty" if dirty else "Clean"
        print(f"Room {location} ({state}) -> {action}")

        if action == "SUCK":
            rooms[location] = False
        else:
            location = "B" if action == "RIGHT" else "A"

    for room, dirty in rooms.items():
        print(f"Room {room}: {'Dirty' if dirty else 'Clean'}")


run_vacuum({"A": True, "B": True}, "A")

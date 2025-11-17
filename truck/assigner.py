# assigner.py

dock_rules = {
    "small": "Dock 1",
    "medium": "Dock 2",
    "large": "Dock 3"
}

assigned = {}
seen_vehicles = {}

def assign_dock(track_id, truck_type):
    if track_id in assigned:
        return assigned[track_id]

    if track_id in seen_vehicles:
        dock = seen_vehicles[track_id]
    else:
        dock = dock_rules.get(truck_type, "General Dock")
        seen_vehicles[track_id] = dock

    assigned[track_id] = dock
    return dock

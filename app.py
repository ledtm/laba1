def assign_technician(ticket, tech, deadline_minutes):
    """Повертає (True, None) або (False, причина). При відмові ticket не змінюється."""
    if ticket["status"] != "new" or ticket["technician_id"] is not None:
        return False, "not_new"
    if not tech["active"]:
        return False, "inactive"
    if tech["prep_minutes"] + tech["travel_minutes"] > deadline_minutes:
        return False, "no_time"
    ticket["technician_id"] = tech["id"]
    ticket["status"] = "in_progress"
    return True, None
if __name__ == "__main__":
    cases = [
        ("AC-01", True, 10, 20, 30),
        ("AC-02", True, 10, 21, 30),
        ("AC-03", False, 10, 15, 30),
    ]
    for name, active, prep, travel, deadline in cases:
        ticket = {"status": "new", "technician_id": None}
        tech = {"id": 7, "active": active, "prep_minutes": prep, "travel_minutes": travel}
        print(name, assign_technician(ticket, tech, deadline), ticket)

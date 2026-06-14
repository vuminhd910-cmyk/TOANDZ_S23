def check_duplicate_id(flight_id, flight_list):
    new_id = flight_id.strip().upper()
    return any(f["flight_id"] == new_id for f in flight_list)

def add_new_flight(flights):
    pass 

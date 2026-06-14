from datetime import datetime, timedelta

def calculate_eta(depart_str, duration_min):
    dt = datetime.strptime(depart_str, "%Y-%m-%d %H:%M:%S")
    eta = dt + timedelta(minutes=duration_min)
    return eta.strftime("%Y-%m-%d %H:%M:%S") 


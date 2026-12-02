SOATLIK_TARIF = 7000  # so'm

parking = {}

def show_cars():
    for plate, hour in parking.items():
        print(f"{plate} - kirish: {hour}:00")

def car_entry(plate, hour):
    parking[plate] = hour
    print(f"Kirdi: {plate}")

def is_parked(plate):
    return plate in parking

def car_exit(plate, exit_hour):
    hours = exit_hour - parking.pop(plate)
    print(f"Chiqdi: {plate}, {hours} soat")
    return hours

def parked_count():
    return len(parking)

def calc_payment(hours):
    return hours * SOATLIK_TARIF

def search_car(q):
    return [p for p in parking if q.lower() in p.lower()]

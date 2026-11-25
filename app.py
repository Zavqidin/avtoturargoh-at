SOATLIK_TARIF = 5000  # so'm

parking = {}

def show_cars():
    for plate, hour in parking.items():
        print(f"{plate} - kirish: {hour}:00")

def car_entry(plate, hour):
    parking[plate] = hour
    print(f"Kirdi: {plate}")

def is_parked(plate):
    return plate in parking

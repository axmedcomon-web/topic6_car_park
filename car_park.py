# name: Ahmed
FIRST_HOUR_FEE = 100
EXTRA_HOUR_FEE = 50
DAILY_MAX = 500
LOST_TICKET_FINE = 300

def is_valid_time(arrive, leave):
    return 0 <= arrive < leave <= 1440


def hours_charged(minutes):
    hours = minutes // 60
    if minutes % 60 != 0:
        hours += 1
    return hours

def parking_fee(hours, weekend=False):
    if hours <= 0:
        return 0
    fee = FIRST_HOUR_FEE + (hours - 1) * EXTRA_HOUR_FEE
    if weekend:
        fee = fee + fee // 2
    if fee > DAILY_MAX:
        fee = DAILY_MAX
    return fee

def calculate_ticket(arrive, leave, weekend=False, lost=False):
    hours = hours_charged(leave - arrive)
    fee = parking_fee(hours, weekend)
    fine = LOST_TICKET_FINE if lost else 0
    return hours, fee, fine, fee + fine


cars = [
    ("Car A", 480, 525, False, False),
    ("Car B", 540, 735, False, False),
    ("Car C", 600, 1080, False, False),
    ("Car D", 450, 620, True, False),
    ("Car E", 700, 650, False, False),
    ("Car F", 720, 900, False, True),
]

tickets = 0
total = 0
top_car = ""
top_pay = -1

for car, arrive, leave, weekend, lost in cars:
    if not is_valid_time(arrive, leave):
        print(car + ": Invalid times")
        continue

    hours, fee, fine, pay = calculate_ticket(arrive, leave, weekend, lost)
    print(f"{car}: {hours} h, fee {fee}, fine {fine}, pay {pay}")

    tickets += 1
    total += pay
    if pay > top_pay:
        top_pay = pay
        top_car = car

print(f"Summary: {tickets} tickets, total {total}, top payer {top_car} with {top_pay}")

print(hours_charged(60))
print(hours_charged(61))
print(hours_charged(30))
print(parking_fee(3))
print(parking_fee(3, True))
print(parking_fee(12))
print(calculate_ticket(0, 90))

import pandas as pd
import random

random.seed(42)

departments = ["General", "Dental", "Eye", "Cardiology", "Orthopedics"]
weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
time_slots = ["Morning", "Afternoon", "Evening"]

records = []

for i in range(1, 201):
    department = random.choice(departments)
    weekday = random.choice(weekdays)
    time_slot = random.choice(time_slots)
    days_ahead = random.randint(0, 30)
    sms_sent = random.choice(["Yes", "No"])

    # Synthetic no-show probability
    probability = 0.15

    if days_ahead > 14:
        probability += 0.20
    if sms_sent == "No":
        probability += 0.15
    if time_slot == "Evening":
        probability += 0.10

    no_show = "Yes" if random.random() < probability else "No"

    records.append({
        "appointment_id": i,
        "department": department,
        "weekday": weekday,
        "time_slot": time_slot,
        "days_booked_ahead": days_ahead,
        "sms_sent": sms_sent,
        "no_show": no_show
    })

df = pd.DataFrame(records)

df.to_csv("data/appointments.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())

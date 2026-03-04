import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

sources = ["Delhi","Mumbai","Hyderabad","Chennai","Bangalore","Kolkata"]
destinations = ["Delhi","Mumbai","Hyderabad","Chennai","Bangalore","Kolkata"]

rows = []

start_date = datetime(2025,1,1)

for i in range(5000):

    source = random.choice(sources)
    destination = random.choice(destinations)

    while destination == source:
        destination = random.choice(destinations)

    date = start_date + timedelta(days=random.randint(0,365))
    hour = random.randint(0,23)

    weekend = 1 if date.weekday() >=5 else 0
    holiday = random.choice([0,1])

    base_demand = random.randint(200,500)

    if weekend:
        base_demand += random.randint(50,200)

    if holiday:
        base_demand += random.randint(100,250)

    if hour in [7,8,9,17,18,19]:
        base_demand += random.randint(100,200)

    seat_capacity = random.choice([500,600,700])

    passenger_count = int(np.random.normal(base_demand,50))

    coaches = seat_capacity//50
    platform = random.randint(1,12)
    delay = random.randint(0,30)

    rows.append([
        i,
        source,
        destination,
        date,
        hour,
        passenger_count,
        seat_capacity,
        coaches,
        platform,
        delay,
        weekend,
        holiday
    ])

df = pd.DataFrame(rows,columns=[
"Train_ID",
"Source",
"Destination",
"Date",
"Hour",
"Passenger_Count",
"Seat_Capacity",
"Coaches",
"Platform_Number",
"Delay_Minutes",
"Weekend",
"Holiday"
])

df["Route"] = df["Source"] + "-" + df["Destination"]

df.to_csv("railway_data.csv",index=False)

print("Dataset Generated")
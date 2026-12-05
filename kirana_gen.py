import csv
import random
import datetime


random.seed(42)

items = {
    "milk_packet": {"weekday_units": 35, "price_inr": 30},
    "bread": {"weekday_units": 18, "price_inr": 40},
    "eggs_tray": {"weekday_units": 8, "price_inr": 90},
}

start_date = datetime.date(2026, 1, 1)

with open("kirana_sales.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["date", "item", "units_sold", "price_inr"])

    for i in range(84):
        current_date = start_date + datetime.timedelta(days=i)
        is_weekend = current_date.weekday() in (5, 6)

        for item, details in items.items():
            base_units = details["weekday_units"]
            weekend_factor = 1.30 if is_weekend else 1.0
            # Small random variation around the weekday/weekend estimate.
            variation = random.uniform(0.95, 1.05)
            units_sold = round(base_units * weekend_factor * variation)

            writer.writerow([
                current_date.strftime("%d/%m/%Y"),
                item,
                units_sold,
                details["price_inr"],
            ])

print("Sales data generated successfully!")
print("File created: kirana_sales.csv")

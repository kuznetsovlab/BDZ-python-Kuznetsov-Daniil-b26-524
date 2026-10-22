import csv

with open("products.csv", "r", encoding = "utf-8", newline="" ) as file:
    reader = csv.DictReader(file)
    with open("expensive.csv", "w", encoding = "utf-8", newline="") as result_file:
        writer = csv.DictWriter(result_file, fieldnames=["name", "category", "price"])

        writer.writeheader()

        for row in reader:
            price = int(row["price"])

            if price > 100:
                writer.writerow(row)




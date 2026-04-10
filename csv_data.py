import csv

file = "/home/andrew/projects/python/practical-python/Work/Data/portfoliodate.csv"

with open(file, newline='') as f:
    rows = csv.reader(f)
    headers = next(rows)
    for row in rows:
        record = dict(zip(headers, row))
        print(record)
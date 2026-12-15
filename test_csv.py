import csv

rows = [f"10.15.0.{i}" for i in range(10, 110)]       # KeToan: 100/117 = 85.5% (vượt)
rows += [f"10.15.0.{i}" for i in range(130, 140)]     # TuVanThue: 10/29 = 34.5% (không vượt)
rows += [f"10.15.0.{i}" for i in range(194, 205)]     # HanhChinh: 11/13 = 84.6% (vượt)

with open("test.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["IPAddress", "ClientId"])
    for ip in rows:
        w.writerow([ip, "00-00-00-00-00-00"])
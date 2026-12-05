n = int(input())
for _ in range(n):
    parts = input().split()
    order_id = parts[0]
    product = parts[1]
    region = parts[2].strip().upper()
    price = float(parts[3])
    quantity = int(parts[4])
    revenue = price * quantity
    label = "high" if revenue >= 1000 else "regular"
    print(f"{order_id} {region} {revenue:.2f} {label}")

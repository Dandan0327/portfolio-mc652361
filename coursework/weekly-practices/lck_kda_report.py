n = int(input())
matches = []

for _ in range(n):
    parts = input().split()
    match_id = parts[0]
    date = parts[1]
    team = parts[2]
    side = parts[3]
    result = parts[4]
    duration = float(parts[5])
    kills = int(parts[6])
    deaths = int(parts[7])
    assists = int(parts[8])
    total_gold = int(parts[9])
    
    if duration >= 30 and deaths > 0:
        kda = (kills + assists) / deaths
        gold_per_min = total_gold / duration
        matches.append((date, team, kills, deaths, assists, kda, gold_per_min))

matches.sort(key=lambda x: (-x[5], -x[6], x[1]))

if len(matches) == 0:
    print("NONE")
else:
    for m in matches[:5]:
        print(f"{m[0]} {m[1]} {m[2]} {m[3]} {m[4]} {m[5]:.2f} {m[6]:.2f}")

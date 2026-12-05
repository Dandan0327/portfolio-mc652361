n = int(input())
players = []

for _ in range(n):
    parts = input().split()
    player_id = parts[0]
    player = parts[1]
    position = parts[2]
    team_id = parts[3]
    games = int(parts[4])
    minutes = float(parts[5])
    points = float(parts[6])
    assists = float(parts[7])
    turnovers = float(parts[8])
    
    if games >= 50 and minutes >= 30 and turnovers > 0:
        ast_to_ratio = assists / turnovers
        points_per_36 = points / minutes * 36
        players.append((player_id, player, team_id, ast_to_ratio, points_per_36, points))

players.sort(key=lambda x: (-x[3], -x[5], x[0]))

if len(players) == 0:
    print("NONE")
else:
    for p in players[:5]:
        print(f"{p[0]} {p[1]} {p[2]} {p[3]:.2f} {p[4]:.2f}")

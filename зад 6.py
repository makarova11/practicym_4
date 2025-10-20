scores = input("Введите счета матчей: ").split()
results = []
for match in scores:
    team1, team2 = map(int, match.split(':'))
    if team1 > team2:
        results.append('1')
    elif team2 > team1:
        results.append('2')
    else:
        results.append('0')
print(' '.join(results))

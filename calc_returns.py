import csv
from math import isnan

# read prices
dates = []
closes = []
with open('prices.csv', newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        dates.append(row['date'])
        closes.append(float(row['close']))

# compute daily returns
returns = []
for i in range(1, len(closes)):
    r = (closes[i] / closes[i-1]) - 1
    returns.append({'date': dates[i], 'return': r})

# average return
avg = sum(r['return'] for r in returns) / len(returns)

# write results
with open('returns.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['date','return'])
    writer.writeheader()
    writer.writerows(returns)

with open('summary.txt', 'w') as f:
    f.write(f'average_daily_return:{avg:.6f}\\n')

print('Done. Created returns.csv and summary.txt')

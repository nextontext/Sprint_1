data = '1h 45m,360s,25m,30m 120s,2h 60s'.split(',')
ans_list = []

for t in data:
       parts = t.split(' ')
       for part in parts:
           if 'm' in part:
                minutes = part.replace('m', '')
                ans_list.append(int(minutes))

print(sum(ans_list))

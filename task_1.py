data = '1h 45m,360s,25m,30m 120s,2h 60s'.split(',')
ans_list = []

for t in data:
    parts = t.split(' ')
    for part in parts:
        if 'm' in part:
            minutes = part.replace('m', '')
            ans_list.append(int(minutes))
        elif 'h' in part:
            hours = part.replace('h', '')
            ans_list.append(int(hours) * 60)
        else:
            seconds = part.replace('s', '')
            ans_list.append(int(seconds) // 60)

print(sum(ans_list))

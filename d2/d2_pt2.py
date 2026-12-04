from collections import Counter

order = open(r'advent-of-code\d2\input.txt').readline()
lst_order = []
for i in order:
    lst_order.append(i)

count_order = Counter(lst_order)
new_order = ''

stations = "roygbv"
new_sta = 'rvbgyo'
lst_sta = []
for i in stations:
    lst_sta.append(i)


for i in new_sta:
    new_order += (i*count_order[i])


def dist_next_station(sta):
    global lst_sta
    dist = 0

    while True:
        dist+=1
        lst_sta.append(lst_sta.pop(0))
        if lst_sta[0] == sta:
            return dist
        

total = 0

for i in new_order:
    total += (dist_next_station(i))

print(total)
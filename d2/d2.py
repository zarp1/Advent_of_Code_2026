order = open(r'advent-of-code\d2\input.txt').readline()
#order = 'vvvvvv'

stations = "roygbv"
lst_sta = []
for i in stations:
    lst_sta.append(i)


def dist_next_station(sta):
    global lst_sta
    dist = 0

    while True:
        dist+=1
        lst_sta.append(lst_sta.pop(0))
        if lst_sta[0] == sta:
            return dist
        

total = 0

for i in order:
    total += (dist_next_station(i))

print(total)
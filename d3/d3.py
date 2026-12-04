map = open(r"Advent_of_Code_2026\d3\input.txt").readlines()

total_squares = 0

for i in range(len(map)):
    map[i] = map[i].replace('\n', '')

# Iter through the intire map
for y in range(len(map)):
    #dist = []
    point = None
    found = False
    #counter = 0
    #print("*"*y)
    for x in range(len(map[y])):
        # Find the first tree
        if (found == False) & (map[y][x] == '#'):
            point = (y,x)
            found = True
            ## ADD ANOTHER FORR LOOP HERE TO CHECK THE NEXT TREES
            continue
        
        if (found) & (map[y][x] == '#'):
            d = (x - point[1])
            try:    
                if (map[point[0]+d][point[1]] == '#') & (map[y][x+d] == '#') & (map[y+d][x+d] == '#'):
                        total_squares+=1
            except:
                 print(f"Error {point} - {d}")


print(point)
#print(dist)
print(total_squares)


def analise_map(map):
    pass   

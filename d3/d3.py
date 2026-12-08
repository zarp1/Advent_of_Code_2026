map = open(r"Advent_of_Code_2026\d3\input.txt").readlines()

total_squares = 0

for i in range(len(map)):
    map[i] = map[i].replace('\n', '')

# Iter through the intire map
for y in range(len(map)):
    for x in range(len(map[y])):
        # Find the first tree
        if (map[y][x] == '#'):
            point = (y,x)
            found = True
            ## ADD ANOTHER FORR LOOP HERE TO CHECK THE NEXT TREES
            for i in range(x+1,len(map[y])):
                 if (map[y][i] == '#'):
                    d = (i - point[1])
                    try:    
                        if (map[point[0]+d][point[1]] == '#') and (map[point[0]][point[1]+d] == '#') and (map[point[0]+d][point[1]+d] == '#'):
                                total_squares+=1
                    except:
                        print(f"Error {point} - {d}")
        
        


print(total_squares)


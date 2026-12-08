MAP = open(r"Advent_of_Code_2026\d3\input.txt").readlines()

total_squares = set()

for i in range(len(MAP)):
    MAP[i] = MAP[i].replace('\n', '')


map = MAP
# Iter through the intire map
for y in range(len(map)):
    for x in range(len(map[y])):
        # Find the first tree
        if (map[y][x] == '#'):
            point = (y,x)
            ## for loop to check the rest of the locations in that line
            for i in range(x+1,len(map[y])):
                 if (map[y][i] == '#'):
                    trans = [y - point[0], i - point[1]]

                    try:    
                        if (map[point[0] + trans[1]][point[1] + trans[0]] == '#') and (map[point[0] + trans[1] + trans[0]][point[1] + trans[0] + trans[1]] == '#'):
                                total_squares.add(tuple(sorted([
                                    (point[0] + trans[1], point[1] + trans[0]),
                                    (point[0] + trans[1] + trans[0], point[1] + trans[0] + trans[1]),
                                    (y, i),
                                    (y, x)
                                ])))
                    except:
                        print(f"Error {point} - {trans}")

            ## for loop for the rest of the map
            for j in range(y+1, len(map)):
                for i in range(len(map[j])):
                    if (map[j][i] == '#'):
                        trans = [j - point[0], i - point[1]]

                        try:    
                            if (map[max(point[0] + trans[1], 0)][max(point[1] + trans[0], 0)] == '#') and (map[max(point[0] + trans[1] + trans[0], 0)][max(point[1] + trans[0] + trans[1], 0)] == '#'):
                                    total_squares.add(tuple(sorted([
                                        (point[0] + trans[1], point[1] + trans[0]),
                                        (point[0] + trans[1] + trans[0], point[1] + trans[0] + trans[1]),
                                        (y, i),
                                        (y, x)
                                    ])))

                        except:
                            print(f"Error {point} - {trans}")

        
        


print(len(total_squares))


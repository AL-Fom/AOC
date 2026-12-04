from pathlib import Path 

filepath = Path(__file__).parent / "AOC_Day3.txt"

multiArray = []

with open(filepath, 'r') as squareMap:
    for line in squareMap:
        line = line.replace("\n", "")
        row = []
        for char in line:
            row.append(char)
        multiArray.append(row)
        
rows = len(multiArray)
columns = len(multiArray[0])
        
number_squares = 0
for topLeftRow in range(0,rows):
    for topLeftColumn in range(0,columns):
        if multiArray[topLeftRow][topLeftColumn] == '#':
            distance = 1
            while topLeftRow + distance < rows and topLeftColumn + distance < columns:
                r2 = topLeftRow + distance
                c2 = topLeftColumn + distance
                if multiArray[topLeftRow][c2] == "#" and multiArray[r2][topLeftColumn] == "#" and multiArray[r2][c2] == "#":
                    number_squares += 1
                distance += 1
                
                
print(number_squares)
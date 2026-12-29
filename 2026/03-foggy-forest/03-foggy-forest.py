#Goal: count number of squares
#Methodology: choose a coordinate, find if (x, y) (x+a, y), (x+a, y+b), (x, y+b) makes a square, a>0, b>0

#Source: https://www.geeksforgeeks.org/python/read-a-file-line-by-line-in-python/
#Extract 03-input.txt into 2d array
with open('03-input.txt') as f:
    content = [line.rstrip() for line in f]
print(content)

width = len(content[0])
height = len(content)

def findSquare(r_start, c_start):
    square_ct = 0

    #Maximum size of a square is determined by the smaller available number of coordinates
    if (width-c_start) > (height-r_start):
        square_size_max = height - r_start
    else:
        square_size_max = width - c_start
        
    print("Starting at " + str(c_start) + ", " + str(r_start) + ". Max square size is " + str(square_size_max))

    for i in range(1, square_size_max):
        #TODO The "Square found" condition is always failing. Why?
        lower_left = content[r_start+i][c_start]
        upper_right = content[r_start][c_start+i]
        lower_right = content[r_start+i][c_start+i]
        print("LL: " + lower_left)
        print("UR: " + upper_right)
        print("LR: " + lower_right)

        if lower_left=='#' and upper_right=='#' and lower_right=='#':
            print("Square found.")
            square_ct += 1
        else: 
            print("No square found.")

    return square_ct
    
total_squares = 0
for r in range(0, height-1):
    for c in range(0, width-1):
        if content[r][c]=='#':
            total_squares += findSquare(r, c)
            print("Current square count: " + str(total_squares))

print("\nFinal square count: " + str(total_squares))

#Answers attempted (too low): 327

#Final answer: 347
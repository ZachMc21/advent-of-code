#Source: https://www.geeksforgeeks.org/python/how-to-read-from-a-file-in-python/
# Open the file in read mode
file = open("02-input.txt", "r")
# Read the entire content of the file
content = file.read()
# Close the file
file.close()

#print(content)

dist = 0
dist_str = "roygbvroygbv"
dist_str_len = len(dist_str)

d = dict(o=1, y=2, g=3, b=4, v=5, r=6)

def getDistance(a, b):
    start = dist_str.index(a)
    dist_str_cut = dist_str[start:]
    #print(dist_str_cut)
    end = dist_str_cut.index(b) + (dist_str_len - len(dist_str_cut))
    if(end-start==0):
        return 6
    return (end-start)

content = "r" + content

for i in range(0, len(content)-1):
    point_a = content[i]
    point_b = content[i+1]
    #print(str(point_a) + ", " + str(point_b))
    step_length = getDistance(point_a, point_b)
    #print("Step distance: " + str(step_length))
    dist = dist + step_length

print(dist)

#Attempted answers (too low): 2562, 3894
#Attempted answers (too high): 3900
#Attempted answers: 3897

#Final answer: 3895
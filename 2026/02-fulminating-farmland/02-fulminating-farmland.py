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

#Part 1 final answer: 3895

#Part 2: rearrange content for maximum distance
r_ct, o_ct, y_ct, g_ct, b_ct, v_ct = 0, 0, 0, 0, 0, 0
for i in range(0, len(content)):
    match content[i]:
        case "r": r_ct+=1
        case "o": o_ct+=1
        case "y": y_ct+=1
        case "g": g_ct+=1
        case "b": b_ct+=1
        case "v": v_ct+=1
        case _: print("Error: invalid waypoint value")

r_ct-=1
o_ct-=1
y_ct-=1
g_ct-=1
b_ct-=1
v_ct-=1
max_dist = r_ct*6 + getDistance('r', 'v') + v_ct*6 + getDistance('v', 'b') + + b_ct*6 + getDistance('b', 'g') + g_ct*6 + getDistance('g', 'y') + y_ct*6 + getDistance('y', 'o') + o_ct*6
print(max_dist)

#Attempted answers (too high): 6373

#Part 2 final answer: 6337
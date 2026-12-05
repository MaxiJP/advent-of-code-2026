
dic = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}

def get_distance(a, b):
    if a < b:
        return b - a
    return b+6 - a

path = input("path: ")

current = 'r'
distance = 0
for next_point in path:
    work = get_distance(dic[current], dic[next_point])
    distance+=work
    current = next_point
print(distance)
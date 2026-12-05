squares = 0

data = []
lol = input()
while lol != "":
    data.append(list(lol))
    lol = input()

for row in data:
    for i in range(len(row)):
        char = row[i]
        if char == '#':
            for j in range(len(row[i+1:-1])):
                subchar = row[i+1:-1][j]
                if subchar == '#':
                    #distance = i+j
                    print(str(i+j) + " on row "+str(row))
        else:
            continue
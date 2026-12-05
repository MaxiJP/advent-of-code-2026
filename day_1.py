from collections import OrderedDict
dictionary = {}
data = []
with open("input_data_1.txt") as f:
  for x in f:
    data.append(x.strip())
f.close()
for piece in data:
    if piece in dictionary:
        dictionary[piece]+=1
    else:
        dictionary.update({piece: 1})
res = OrderedDict(sorted(dictionary.items(), key=lambda item: item[1]))
value = int(list(res.keys())[0]) * int(list(res.keys())[1]) * int(list(res.keys())[2])
print(value)
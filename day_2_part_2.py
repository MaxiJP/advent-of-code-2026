
dic = {'r':0,'v':0,'b':0,'g':0,'y':0,'o':0}
path = input("path: ")
for point in path:
    dic[point]+=1
best_path = ""
for key in dic:
    for i in range(dic[key]):
        best_path = best_path + key
print(best_path)
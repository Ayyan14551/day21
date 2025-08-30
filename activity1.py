list=[2,4,6,8,10]
print(f"length of my list{len(list)}")

max = max(list)
print(f"max number in my list:{max}")

min =min(list)
print(f"min number in my list:{min}")

list.append(4)
print(f"list after append{list}")

count=list.count(2)
print(f"count 3 in list{count}")

list.expand(6,7)
print(f"the list after expand {list}")
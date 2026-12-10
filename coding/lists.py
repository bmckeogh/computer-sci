mylist = ["1","2","3"]
mylist.append("6")
print (mylist)

list2 = ["a","b"]
mylist.extend(list2)
print(mylist)

mylist.insert(2,'apple')
print(mylist)

mylist.remove("2")
print (mylist)

value_pos_2 = mylist.pop(0)
print(value_pos_2)

#mylist.clear
#print(mylist)

y = mylist.index("a")
print ("'a'is in the position",y)

x = mylist.count("6")
print ("'3' appears in the list",x)

mylist.sort()
print (mylist)

mylist.reverse()
print (mylist)

mylist.copy()
print (mylist)
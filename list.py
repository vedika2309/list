lst = ['apple', 'guava', 'mango', 'banana', 'kiwi']

print("lenght of list:", len(lst))
print("first element of ist:", lst[0])
print("last element of list:", lst[-1])

lst.append('papaya')
print("updated list:", lst)

lst.remove('guava')
print("updated list:", lst)

lst.sort()
print("updated list:", lst)

lst.pop(1)
print("updated list:", lst)

lst.reverse()
print("updated list:", lst)

print("multiplcation on list", 2*lst)

lst = lst[:4]
print("sliced list:", lst)

lst.clear()
print("updated list:", lst)

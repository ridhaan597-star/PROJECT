import array as x 
a = x.array('i', [1, 3, 5, 3, 7, 9, 3])
print("Original array: ", (a))
print("Number of occurrences of the number 3 in the said array: ")
print(a.count(3))
a.reverse()
print("Reverse the order of the items:")
print(a)
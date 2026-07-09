a = {1,2,3,4}
b = {1,2,7,8}
print(a.intersection(b))
print(a.union(b))
print(a.difference(b))
print(b.difference(a))
print(a.symmetric_difference(b))
a.update([10])
print(a)
a.add(12)
print(a)
a.remove(12)
print(a)
a.discard(8)
print(a)
print(a.pop())
a.clear()
print(a)

print()
setx = {"green","blue"}
sety = {"blue","yellow"}
print("Original set elements:")
print(setx)
print(sety)
print("\nIntersection of two said sets:")
setz = setx.intersection(sety)
print(setz)


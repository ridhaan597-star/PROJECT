n1 = [1, 2, 3]
n2 = [4, 5, 6]
r = map(lambda x, y: x + y, n1, n2)
print(list(r))
nums = [1, 2, 3, 4, 5]  
def sq(n):    
    return n*n  
s = list(map(sq, nums))
print(s)

# Zip elements of two lists
s1 = {2, 3, 1}
s2 = {'b', 'a', 'c'}
s3 = list(zip(s1, s2))
print(s3,"\n")
l1 = [10, 20, 30, 40]
l2 = [100, 200, 300, 400]
for x, y in zip(l1, l2[::-1]):
    print(x, y)
s = ['reliance', 'infosys', 'tcs']
p = [2175, 1127, 2750]
n = {s: p for s,p in zip(s, p)}
print('\n{}'.format(n))

for i in range(10):
	if i == 5:
		print(exit)
		exit()
	print(i)

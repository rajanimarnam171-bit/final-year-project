#print("hello world");


x=10
x=20
print(id(x))

x=10
y=10
print(id(x))
print(id(y))

import sys
print("base size of INTEGER in BYTES:",sys.getsizeof(1073741824))
print("base size of FLOAT ini BYTES:",sys.getsizeof(00.1))
print("base size of COMPLEX ini BYTES:",sys.getsizeof(1+2J))
print("base size of STRING ini BYTES:",sys.getsizeof("RAJANI❤️"))
print("base size of  Boolean ini BYTES:",sys.getsizeof(False))
print("base size of LIST ini BYTES:",sys.getsizeof([1,2,3]))
print("base size of TUPLE ini BYTES:",sys.getsizeof((1,2,)))
print("base size of SETS ini BYTES:",sys.getsizeof(set()))
print("base size of SETS ini BYTES:",sys.getsizeof({1,2,3,4,5,6}))
print("base size of DICTIONARY ini BYTES:",sys.getsizeof({"age":23,}))

import sys
print("Range base over head in BYTES:",sys.getsizeof(range(0,100)))
print("INTEGER size  in BYTES:",sys.getsizeof(int))

print("frozenaet size  in BYTES:",sys.getsizeof(frozenset()))





















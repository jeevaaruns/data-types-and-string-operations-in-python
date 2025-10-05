Name = "dhanyashree"
Age = 12
is_student = True
weight = 36.5
print("data type of name is" ,type(Name))
print("data type of age is" ,type(Age))
print("data type of is_student is" ,type(is_student))
print("data type of weight is" ,type(weight))
Age = str(Age)
print("data type of age is" ,type(Age))
weight = int(weight)
print("data type of weight is" ,type(weight))
Age = float(Age)
print("data type of age is" ,type(Age))

football = "FIFA WORLD CUP 2022"
print(len(football))
print(football[0])
print(football[8])
print(football[5:14])
print(football[5:])
print(football[:14])
print(football[::-1])
print(football[::2])

name= input("enter your name : ")
message= input("enter you congratulation msg : ")
final_msg= message + " " + name
print(final_msg)
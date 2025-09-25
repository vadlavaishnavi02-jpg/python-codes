num1= int(input("Enter first integer:"))
num2=int(input("Enter second integer"))

#Bitwise AND
bitwise_and = num1 & num2

#Bitwise OR
bitwise_or=num1|num2

#Bitwise XOR 
bitwise_xor= num1^num2
 
#Bitwise NOT
bitwise_not=~num1
bitwise_not=~num2

#Bitwise Left shift 
bitwice_leftshift=num1>>1  

#Bitwise Right shift
right_shift=num2>>2

print(f"\nBitwise AND of {num1} & {num2}={bitwise_and} ")
print(f"\n Bitwise OR of {num1} | {num2} = {bitwise_or}")
print(f"Bitwise XOR of {num1} ^ {num2} = {bitwise_xor}")
print(f"\n Bitwise NOT of {num1} = {bitwise_not}")
print(f"\n Bitwise NOT of {num2} = {bitwise_not}")
print(f"\n Bitwise right shift of {num2} >> 2 = {right_shift}") 
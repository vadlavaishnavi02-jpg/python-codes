#BMI
print("---Method 1---")
Weight= int(input("Enter The Value:"))
Height=int(input("Enter The Height"))
BMI=Weight/Height
if BMI<=50: 
    print("UNDER WEIGHT")
elif BMI>=50 and BMI<80:
    print("NORMAL WEIGHT")
else:
    print("OVER WEIGHT")
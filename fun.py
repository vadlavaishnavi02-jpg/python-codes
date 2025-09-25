# scope of variables:
x= 100
def function():
    y= 50
    print("inside function,x=",x)
    print("inside function,y=",y)
function()
print(f"out function x={x}")

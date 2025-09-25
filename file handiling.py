#write()
f=open("data.txt","w")
f.write("hello python!\n")
f.close()

#writelines
f=open("vaishnavi.txt","w")
f.writelines(["vaishnavi\n","o+ blood group\n"])
f.close()

f=open("vaishnavi.text","w")
f.writelines(["read\n","first5\n","characters"])
f.close()

#read 
f=open("vaishnavi.text","r")
print(f.read(5))
f.close()

f=open("chary.text","r")
print(f.read(5))
f.close()

#readline
f=open("vaishnavi.txt","r")
lines=f.readlines()
print(lines)
f.close

#random access fileoperation
  
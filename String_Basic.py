name="ram"
print(name)
print(id(name))
print(name[0])
# name[0]='p'
name="sita"
print(name)
print(id(name))
# given string -->featch one by one char
for ch in name:
    print(ch)

x="Maharashtra"
print(len(x))

for ch in range(len(x)-1,-1,-1):
    print(x[ch])
    
#count length without len()

x="india"
ct=0
for  ch in x:
    ct+=1
print(ct)

#methods.
x="India"
print(x.upper())
print(x.lower())
x="Hello how are you..?"
print(x.title())
print(x.capitalize())
x="India"
print(x.swapcase())
print(x.replace('dia','x'))
print(x.replace('i','z'))

x="apple,banana,grapes"
print(x.count('p'))
print(x.index('e'))
print(x.find('l'))#character show
print(x.find('v'))#give -1
print(x.find(''))#give0
print(x.split(','))#sparate 

#checking methods-->True/False.
x="hello"
print(x.upper())
print(x.isupper())
print(x.islower())
#check-->all alphabets
print(x.isalpha())

x="1234"
print(x.isdigit())
#alpha+num
x="al1234"
print(x.isalnum())
print(x.startswith("al"))
print(x.startswith("cal"))
print(x.endswith("4"))

#white space-->remove
x="  hello  "
print(len(x))
x=x.strip()#remove space from both side 
print(len(x))
x=x.rstrip()
x=x.lstrip

a=int(input("enter the name:"))
user=int(input("Enter the char"))
ct=0
for ch in a:
   if a==user:
    ct+=1
    print(ct)

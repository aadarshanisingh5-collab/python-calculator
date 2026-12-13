print(" welcome to my calculator")
print("enter two number a and b")
a= int(input("enter a:"))
b= int(input("enter b:"))
choice= input("what operation you want to present?").lower()
if choice == "sum":
    print("sum",a+b)
elif choice == "sub":
 print("sub:",a-b)
elif choice == "product":
 print("product:", a*b)
elif choice == "division":
  print("divison:", a/b)
elif choice == "percentage":
  print("percentage", (a/b)*100)
if choice == "remainder":
  if a>=b:
    print("remainder", a%b)
  else: print("invalid input a should be greater then b")
elif choice == "square": 
  print("square:", a**2, b**2)
  
else: print("invald input")
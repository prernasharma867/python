def factorial_num(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i      
print(fact)
      
    
a = int(input("enter the input :"))
factorial_num(a)
number=int(input("Enter the number: "))
count=0
for i in range(number):
    if number%i==0:
        count=count+i
        if count-number==number:
            print("The perfect number")
        else:
            print("Not perfect sorry")
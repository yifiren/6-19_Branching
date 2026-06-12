KW_hours=int(input("Enter the KW hours used: "))
print(KW_hours)
if KW_hours >= 1000:
    print("Amount owed is $",(1000*7.633+9.259*(KW_hours-1000))/100,sep="")
else:
    print("Amount owed is $",(KW_hours*7.633)/100,sep="")

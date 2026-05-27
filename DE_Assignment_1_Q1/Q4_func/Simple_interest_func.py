def simple_interest(p,r,t):
    return (p*r*t)/100
p=int(input("Enter principal amount:"))
r=int(input("Enter rate of interest:"))
t=int(input("Enter no.of years:"))
simple_interest=simple_interest(p,r,t)
print("Simple Interest:", simple_interest)
sp1=int(input("Enter first cyclist speed "))
sp2=int(input("Enter second cyclist speed "))
sp3=int(input("Enter third cyclist speed "))

avg=(sp1+sp2+sp3)/3

print("Average speed is ", avg)

if sp1>avg and sp2>avg and sp3>avg:
    print("All cyclist are above average")
elif sp1>avg and sp2>avg and sp3<avg:
    print("Cyclist three is below average")
elif sp1>avg and sp2<avg and sp3<avg:
    print("Cyclist two and three are below average")
elif sp1>avg and sp2<avg and sp3>avg:
    print("Cyclist two is below average")
elif sp1<avg and sp2>avg and sp3>avg:
    print("Cyclist one is below average")
elif sp1<avg and sp2<avg and sp3>avg:
    print("Cyclist one and two are below average")
elif sp1<avg and sp2<avg and sp3<avg:
    print("All cyclist are below below average")
elif sp1<avg and sp2>avg and sp3<avg:
    print("Cyclist one and three are below average")
else:
    print("invalid output")
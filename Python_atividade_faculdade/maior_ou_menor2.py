n1=int(input("Digite número: "))
n2=int(input("Digite número: "))
n3=int(input("Digite número: "))

print(f"A={n1}\nB={n2}\nC={n3}")

m=n1
n=n1

if n2>m:
    m=n2
elif n3>m:
    m=n3
elif n2<n:
    n=n2
else:
    n=n3
    
print(f"O Número maior é {m} e o menor {n}")
import math
while True:
    print("""
1 = Segi 4
2 = Segi 3
3 = Lingkaran 
4 = Keluar    
""")
    choice=int(input("Tentukan Angka"))
    if choice == 1:
        l=int(input("Lebar?"))
        p=int(input("Panjang?"))
        print("Luas=", p*l)
        print("Keliling =", 2*(p+l))
    elif choice == 2:
        a=int(input("alas?"))
        t=int(input("Tinggi?"))
        b=int(input("sisi miring (b)?"))  # perlu input sisi ketiga untuk segitiga
        luas=a*t*1/2
        keliling=a+t+b
        print("Luas=", luas)
        print("Keliling =", keliling)
    elif choice == 3:
        r=int(input("Radius?"))
        luas=r*r*math.pi
        keliling=2*math.pi*r
        print(f"Luas={luas}")
        print(f"Keliling={keliling}")
    elif choice == 4:
        break
    else:
        print("tidak sesuai")

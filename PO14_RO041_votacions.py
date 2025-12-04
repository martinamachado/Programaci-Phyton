#PO14_RO041_votacions.py

i = 1
while i < n + 1:
    print("vot", i , "=", end = " ")
    vot = int(input())
    if vot == 1:
        vot_si = vot_si + 1
    elif vot == 1:
        vots_no = vots_no + 1
    else:
        print("opció eròni, vot nul")
        vots_nuls = vots_nuls + 1
        
print("total de vots: ", n)

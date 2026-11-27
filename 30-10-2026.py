# CATATAN:

buah = ["mangga", "jeruk"]

print (buah[1])

buah.insert(0, "apel")
buah.insert(2, "semangka")
buah.append("pisang")
print("setelah ditambah:", buah)

buah.pop(0)
buah.pop(1)
buah.pop()
print("setelah dihapus", buah)


# 1)
orang = ["budi", "siti"]
orang.insert(0, "roni")
orang.append("dewi")
orang.pop(0)
print("hasil akhir:", orang)


# 2)
daftarlagu = ["ini abadi", "monokrom"]
daftarlagu.insert(1, "everything u are")
daftarlagu.append("aitakatta (eww)")
daftarlagu.pop(0)
print("hasil akhir:", daftarlagu)


# 3)
tas = ["pedang kayu", "perisai besi"]
tas.insert(0, "potion darah")
tas.insert(2, "bursa panah")
tas.pop()
print("hasil akhir:", tas)

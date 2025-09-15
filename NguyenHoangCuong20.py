def MaHoaCaesar(Plaintext, k):
    ket_qua = ""
    for ky_tu in Plaintext:
        if ky_tu.isalpha():
            base = ord('A') if ky_tu.isupper() else ord('a')
            ket_qua += chr((ord(ky_tu) - base + k) % 26 + base)
        else:
            ket_qua += ky_tu
    return ket_qua
k = 20
Plaintext = "NguyenHoangCuong"
Ciphertext = MaHoaCaesar(Plaintext, k)
print("Plaintext :", Plaintext)
print("Ciphertext:", Ciphertext)

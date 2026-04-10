from Crypto.Util import number

bit = 1024  # Số bit của p và q
e = 17       # Số e
cnt = 20       # Số lượng khóa muốn tạo

with open("list_key.txt", "w") as f:
    for _ in range(cnt):
        p = number.getPrime(bit)
        q = number.getPrime(bit)
        n = p * q
        f.write(f"{n}:{e}\n")

print(f"Đã tạo xong {cnt} khoá công khai")
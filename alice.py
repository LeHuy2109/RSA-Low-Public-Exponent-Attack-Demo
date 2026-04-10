
plain_text = "Tran Le Huy - B23DCAT135, day la bi mat."
cnt = 17    # Số bản mã muốn gửi

def text_to_int(text):
    return int.from_bytes(text.encode(), 'big')

# Đọc n, e từ file
list_keys = []
with open("list_key.txt", "r") as f:
    for line in f:
        n, e = map(int, line.strip().split(':'))
        list_keys.append((n, e))

m_int = text_to_int(plain_text)
captured_data = []

# Mã hóa
for i in range(min(cnt, len(list_keys))):
    n, e = list_keys[i]
    c = pow(m_int, e, n)
    captured_data.append(f"{c}:{n}")

# Ghi vào file
with open("capture.txt", "w") as f:
    f.write("\n".join(captured_data))

print(f"Đã gửi {len(captured_data)} bản mã")
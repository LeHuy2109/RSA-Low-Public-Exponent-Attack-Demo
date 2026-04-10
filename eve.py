import time

# Thuật toán Euclid mở rộng
def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

# Hàm tìm nghịch đảo modulo
def mod_inverse(a, m):
    try:
        return pow(a, -1, m)
    except ValueError:
        return None

# Hàm tìm căn bậc n của số nguyên x
def integer_nth_root(x, n):
    low, high = 0, x
    ans = 0
    while low <= high:
        mid = (low + high) // 2
        if mid == 0: 
            low = 1
            continue
        if pow(mid, n) <= x:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
    return ans

# Hàm giải hệ phương trình đồng dư
def solve_crt(c_list, n_list):
    total_n = 1
    for n in n_list: total_n *= n
    
    result_x = 0
    for i in range(len(c_list)):
        z_i = total_n // n_list[i]
        y_i = mod_inverse(z_i, n_list[i])
        result_x += c_list[i] * z_i * y_i
    return result_x % total_n

c_list, n_list = [], []

with open("capture.txt", "r") as f:
    for line in f:
        c, n = map(int, line.strip().split(':'))
        c_list.append(c)
        n_list.append(n)

print(f"Bắt được {len(c_list)} cặp (c, n)")

while True:
    try:
        e_input = input("\nNhập số e để thử tấn công: ")
        
        if e_input.lower() == 'exit':
            break
        start = time.perf_counter()
        e_guess = int(e_input)

        x = solve_crt(c_list, n_list)
        m_int = integer_nth_root(x, e_guess)

        end = time.perf_counter()
        print(f"Thời gian: {end - start:.6f} giây")
        print(f"Bản rõ tìm được: {m_int}")
        try:
            m_text = m_int.to_bytes((m_int.bit_length() + 7) // 8, 'big').decode()
            print(f"Chuyển sang văn bản: {m_text}")
        except:
            print("Không chuyển được")
    except Exception as err:
        print(f"Lỗi: {err}")
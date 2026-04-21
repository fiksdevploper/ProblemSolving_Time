def cek_genap(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return result

data = [1, 2, 3, 4, 5, 6]
# print(cek_genap(data))
print(data)
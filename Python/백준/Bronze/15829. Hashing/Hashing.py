n = int(input())
s = input()
alpha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
hash_value = 0

for i in range(n):
    hash_value += (alpha.index(s[i]) + 1) * 31 ** i

print(hash_value % 1234567891)
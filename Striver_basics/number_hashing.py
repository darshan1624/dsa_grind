# Number hasing with input array, input search values.

num = int(input())
seq = []

for i in range(num):
    element = int(input())
    seq.append(element)

hash_array = [0] * 11
for i in range(num):
    hash_array[seq[i]] = hash_array[seq[i]] + 1


print(seq)
print(hash_array)

search_times = int(input())
for i in range(search_times):
    search_value = int(input())
    print(search_value)
    count = hash_array[search_value]
    print(f'count of {search_value}: {count}')
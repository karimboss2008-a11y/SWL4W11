
def insertion_sort(arr):
    i = 1
    while i in range(5,0,-1):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
valueKey = [5,2,9,1,6]
result = insertion_sort(valueKey)


print(result)









































def insertion_sort(arr):
    i = 1
    while i < len(arr):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
valueKey = [5,2,9,1,6]
result = insertion_sort(valueKey)
print(result)




































def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
print(insertion_sort([1, 2, 7, 8, 9, 1]))

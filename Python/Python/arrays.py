#  1. Add integer values of an array

def sum_array(arr):
    return sum(arr)

print(sum_array([1, 2, 3, 4]))

#  2. Average value of array

def average_array(arr):
    return sum(arr) / len(arr)

print(average_array([1, 2, 3, 4]))


# 3. Find index of an element

arr = [10, 20, 30, 40]
element = 30

print("Index:", arr.index(element))


#  4. Check if array contains a value

def contains(arr, value):
    return value in arr

print(contains([1, 2, 3], 2))


#  5. Remove a specific element

def remove_element(arr, value):
    arr.remove(value)
    return arr

print(remove_element([1, 2, 3, 2], 2))


#  6. Copy array

def copy_array(arr):
    return arr.copy()

print(copy_array([1, 2, 3]))


#  7. Insert element at specific position

def insert_element(arr, pos, value):
    arr.insert(pos, value)
    return arr

print(insert_element([1, 2, 3], 1, 10))


#  8. Find min and max


def min_max(arr):
    return min(arr), max(arr)

print(min_max([5, 2, 9, 1]))


#  9. Reverse array

def reverse_array(arr):
    return arr[::-1]

print(reverse_array([1, 2, 3]))


#  10. Find duplicate values

def find_duplicates(arr):
    duplicates = []
    for i in arr:
        if arr.count(i) > 1 and i not in duplicates:
            duplicates.append(i)
    return duplicates

print(find_duplicates([1, 2, 2, 3, 3, 4]))


# 11. Common values between two arrays

arr1 = [1, 2, 3]
arr2 = [2, 3, 4]

common = list(set(arr1) & set(arr2))
print("Common elements:", common)


# 12. Remove duplicate elements

def remove_duplicates(arr):
    return list(set(arr))

print(remove_duplicates([1, 2, 2, 3]))

# 13 & 14. Second largest number

def second_largest(arr):
    arr = list(set(arr))
    arr.sort()
    return arr[-2]

print(second_largest([10, 20, 30, 40]))


# 15. Count even and odd numbers

def count_even_odd(arr):
    even = 0
    odd = 0
    for i in arr:
        if i % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd

print(count_even_odd([1, 2, 3, 4, 5]))


# 16. Difference between largest and smallest

def difference(arr):
    return max(arr) - min(arr)

print(difference([1, 2, 10, 4]))


# 17. Check if array contains two elements (12, 23)

def contains_both(arr):
    return 12 in arr and 23 in arr

print(contains_both([12, 5, 23, 7]))


# 18. Remove duplicates and return new array

arr = [1, 2, 2, 3, 4, 4]

new_arr = []
for i in arr:
    if i not in new_arr:
        new_arr.append(i)

print("New array:", new_arr)


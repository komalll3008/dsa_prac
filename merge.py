def merge_sort(arr):
    if len(arr) <= 1:
        return arr


    global partition
    partition=0

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    partition+=1
    return Merge(left, right)

def Merge(left, right):
    final = []
    global comp
    comp=0

    i=j=0

    while i < len(left) and j < len(right):
        comp+=1
        if left[i] < right[j]:
            final.append(left[i])
            i += 1

        else:
            final.append(right[j])
            j += 1

    final.extend(left[i:])
    final.extend(right[j:])

    return final


arr = [28, 17, 44, 5, 10, 81, 1]

sorted_arr=merge_sort(arr)
print("Sorted array: ",sorted_arr)
print("Total partition: ",partition)
print("Total Comparisons: ",comp)
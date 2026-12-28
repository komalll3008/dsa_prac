#binary search

# def binary(arr,target):
#     low=0
#     high=len(arr)-1
#     while low<=high:
#         mid=(low+high)//2

#         if arr[mid]==target:
#             return mid

#         elif arr[mid]<target:
#             low=mid+1

#         else:
#             high=mid-1

#     return -1

# arr=[1,3,4,6,8,9]
# r=binary(arr,9)
# print('target:',r)


#merge sort

# arr=[54,89,76,34,12,90]
# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr

#     mid=len(arr)//2

#     left_h=arr[:mid]
#     right_h=arr[mid:]

#     left_h=merge_sort(left_h)
#     right_h=merge_sort(right_h)
#     return merge(left_h,right_h)

# def merge(left,right):
#     new=[]
#     i=j=0

#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             new.append(left[i])
#             i+=1

#         else:
#             new.append(right[j])
#             j+=1

#     new.extend(left[i:])
#     new.extend(right[j:])
#     return new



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

arr=[54,89,76,34,12,90]
def merge_sort(arr):
    if len(arr)<=1:
        return arr

    mid=len(arr)//2

    left_h=arr[:mid]
    right_h=arr[mid:]

    left_h=merge_sort(left_h)
    right_h=merge_sort(right_h)
    return merge(left_h,right_h)

def merge(left,right):
    new=[]
    i=j=0

    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            new.append(left[i])
            i+=1

        else:
            new.append(right[j])
            j+=1

    new.extend(left[i:])
    new.extend(right[j:])
    return new


#bubble sort

# def bubble(arr):
#     n=len(arr)
#     for i in range(n):
#         swpped=False
#         for j in range(0,n-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#                 swpped=True
#         if not swpped:
#             break
#     return arr

# arr=[32,76,98,43,12,9]
# r=bubble(arr)
# print('sorted: ',r)



#Quick sort

# def quick_sort(arr,low,high):
#     if low<high:
#         pivot=partition(arr,low,high)
#         quick_sort(arr,low,pivot-1)
#         quick_sort(arr,pivot+1,high)
#     return arr

# def partition(arr,low,high):
#     p=arr[low]
#     i=low+1
#     j=high

#     while True:
#         while i<=j and arr[i]<=p:
#             i+=1

#         while i<=j and arr[j]>=p:
#             j-=1

#         if i<=j:
#             arr[i],arr[j]=arr[j],arr[i]

#         else:
#             break

#     arr[low],arr[j]=arr[j],arr[low]
#     return j

# arr=[34,78,65,76,32,90]
# r=quick_sort(arr,0,len(arr)-1)
# print('sorted: ',r)
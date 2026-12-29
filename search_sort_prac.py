
#----Linear sort

# def linear(arr,target):
#     for i in range(len(arr)):
#         if target==arr[i]:
#             print("target found at index: ",i)
#     return -1
# arr1=[32,76,54,98,11]
# t=linear(arr1,54)


#----Binary Search

# def binary(arr,target):
#     low=0
#     high=len(arr)-1

#     while low<=high:

#         mid=(low+high)//2

#         if arr[mid]==target:
#             print("target found at: ",mid)
#             return mid 
        
#         elif arr[mid]<target:
#             low=mid+1
#         else:
#             high=mid-1
#     return -1

# arr1=[45,56,67,89,90,99]
# print(binary(arr1,89))





# #----Bubble sort 

# def bubble(arr):
#     n=len(arr)
#     for i in range(n):
#         swapped=True
#         for j in range(0,n-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]

#     return arr

# arr1=[54,87,76,56,45,32]
# print("unsorted: ",arr1)
# print("Sorted array is: ",bubble(arr1))






#----merge sort

# def mer_sort(arr):
#     if len(arr)<=1:
#         return arr
    
#     mid=len(arr)//2
#     left=arr[:mid]
#     right=arr[mid:]

#     left=mer_sort(left)
#     right=mer_sort(right)
#     return merge(left,right)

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

# arr1=[43,76,98,31,21,54,76,96]
# print("sorted",mer_sort(arr1))






#----Quick sort

def quick_sort(arr,low,high):
    if low<high:
        pivot=partition(arr,low,high)
        quick_sort(arr,low,pivot-1)
        quick_sort(arr,pivot+1,high)

def partition(arr,low,high):
    p=arr[low]
    i=low+1
    j=high

    while True:
        while i<=j and arr[i]<=p:
            i+=1
        while i<=j and arr[j]>=p:
            j-=1
        if i<=j:
            arr[i],arr[j]=arr[j],arr[i]
        else:
            break
    
    arr[low],arr[j]=arr[j],arr[low]
    return j

arr=[10,80,76,54,70]
quick_sort(arr,0,len(arr)-1)
print(arr)


    
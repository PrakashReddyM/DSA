def quick_sort(arr,low,high):
    if low < high:
        p = partition(arr,low,high)

        quick_sort(arr,low,p-1)
        quick_sort(arr,p+1,high)

def partition(arr,low,high):
    pivot = arr[low]
    i  = low + 1
    j = high

    while i <= j:
        while i<=high and arr[i] <= pivot:
            i += 1
        while j>=low and arr[j] > pivot:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
    arr[low], arr[j] = arr[j], arr[low]
    return j

nums = [5,4,3,9,8,7]

quick_sort(nums,0,len(nums)-1)

print('Quick Sort:',nums)
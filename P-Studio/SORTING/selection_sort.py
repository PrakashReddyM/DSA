def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min = i
        for j in range(i+1,n):
            if arr[min] > arr[j]:
                min = j
        arr[i], arr[min] = arr[min], arr[i]
    
    print('Selection Sort:',arr)

nums = [5,4,6,3]

selection_sort(nums)
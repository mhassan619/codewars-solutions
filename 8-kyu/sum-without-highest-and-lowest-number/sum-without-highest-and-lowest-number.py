def sum_array(arr):
    if not arr or len(arr) == 0 or len(arr) == 1:
        return 0
    else:
        arr.sort()
        return sum(arr) - arr[0] - arr[len(arr) - 1]
def arraymean(arr,arr_size):
    total_suum=0
    for i in range(0,arr_size):
        total_suum +=arr[i]
    return float(total_suum/arr_size)
def arraymeadian(arr,arr_size):
    sorted(arr)
    if arr_size % 2!=0:
        return float(arr[int(arr_size/2)])
    return float((arr[int((arr_size-1/2))]+arr[int(arr_size/2)])/2.0)
arr=[1,4,5,2,5,8,5,2,6,8]
arr_size=len(arr)
print("mean =",arraymean(arr,arr_size))
print("median =",arraymeadian(arr,arr_size))

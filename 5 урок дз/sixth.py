nums = [2, 4, 6, 13, 23, 54, 67, 87, 98, 100]
target = 2

def find_number(nums, target: int) -> int:
    min = 0
    max = len(nums) - 1
    while min <= max:
        mid = (min + max) // 2
        if target == nums[mid]:
            return mid
        elif target < nums[mid]:
            max = mid - 1
        else:
            min = mid + 1
    return nums[mid]

    
print(find_number(nums, target))
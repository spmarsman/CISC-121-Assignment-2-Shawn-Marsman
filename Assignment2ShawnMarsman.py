#Distinct
def distinct(nums):
    found = []
    same = False
    for x in range(len(nums)):
        for y in range(len(found)):
            if nums[x] ==  found[y]:
                same = True
        if same == False:
            found.append(nums[x])
    return len(found)


#Max product of three
def maxProduct(nums):
    nums = nums.sort()
    potential1 = nums[0] * nums[1] * nums[-1]
    potential2 = nums[-1] * nums[-2] * nums[-3]
    if potential1 > potential2:
        return potential1
    return potential2

#Abs distinct
def absDistinct(nums):
    found = []
    for x in range(len(nums)):
        if abs(nums[x]) not in found:
            found.append(abs(nums[x]))
    return len(found)

#Min Abs Sum of two
def minAbsSum(nums):
    min = abs(nums[0] + nums[1])
    for x in range(len(nums)):
        for y in range(x, len(nums)):
            if abs(nums[x] + nums[y]) < min:
                min = abs(nums[x] + nums[y])
    return min

#Triangle
def triangle(nums):
    for x in range(len(nums)):
        for y in range(len(nums)):
            for z in range(len(nums)):
                if nums[x] != nums[y] != nums[z]:
                    if nums[y] +nums[z] != nums[x]:
                        if nums[z] +nums[x] != nums[y]:
                            return 1
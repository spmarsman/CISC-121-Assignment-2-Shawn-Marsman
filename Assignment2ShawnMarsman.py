#Distinct
def distinct(nums):
    #initial variable setup
    found = []
    same = False
    #loop to go through all numbers
    for x in range(len(nums)):
        #loop to go through found numbers
        for y in range(len(found)):
            #checking if it is in found numbers
            if nums[x] ==  found[y]:
                same = True
        #adding to found numbers if not already there
        if same == False:
            found.append(nums[x])
        same = False
    #output
    return len(found)


#Max product of three
def maxProduct(nums):
    #initial variable setup
    nums = nums.sort()
    potential1 = nums[0] * nums[1] * nums[-1]
    potential2 = nums[-1] * nums[-2] * nums[-3]
    #seeing between 2 posibilities
    if potential1 > potential2:
        #output
        return potential1
    #output
    return potential2

#Abs distinct
def absDistinct(nums):
    #initial variable setup
    found = []
    #loop to check if found
    for x in range(len(nums)):
        #checking if already found
        if abs(nums[x]) not in found:
            found.append(abs(nums[x]))
    #output
    return len(found)

#Min Abs Sum of two
def minAbsSum(nums):
    #initial variable setup
    min = abs(nums[0] + nums[1])
    #loop to check first num in addition
    for x in range(len(nums)):
        #loop to check second number in addition
        for y in range(x, len(nums)):
            #checking if less than minimum
            if abs(nums[x] + nums[y]) < min:
                min = abs(nums[x] + nums[y])
    #output
    return min

#Triangle
def triangle(nums):
    #loop for number 1
    for x in range(len(nums)):
        #loop for number 2
        for y in range(len(nums)):
            #loop for number 3
            for z in range(len(nums)):
                #checking if they are equal
                if nums[x] != nums[y] != nums[z]:
                    #checking if they add to a different number
                    if nums[y] +nums[z] != nums[x]:
                        if nums[z] +nums[x] != nums[y]:
                            if nums[x] +nums[y] != nums[z]:
                                #output
                                return 1
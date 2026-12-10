
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        position = {}

        # Store each number and its index
        for i in range(len(nums)):
            position[nums[i]] = i

        # Perform replacement operations
        for old, new in operations:

            index = position[old]

            nums[index] = new

            del position[old]

            position[new] = index

        return nums
        
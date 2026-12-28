class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashTable: dict[int, int] = {}
        for i in range(0, len(nums)):
            num = nums[i]
            j = hashTable.get(target-num, None)
            if (j != None):
                return [j, i]
            else:
                hashTable[num] = i
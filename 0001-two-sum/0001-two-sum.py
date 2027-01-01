class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        numbers_seen = {}

        for index, number in enumerate(nums):

            required_number = target - number

            if required_number in numbers_seen:
                return [numbers_seen[required_number], index]

            numbers_seen[number] = index
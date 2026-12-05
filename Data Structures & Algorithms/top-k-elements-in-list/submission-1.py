from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = defaultdict(int)
        count_to_num_list = defaultdict(list)
        n = len(nums)
        count_arr = [[]] * n
        output = []

        for num in nums:
            num_to_count[num] += 1
        
        for num, count in num_to_count.items():
            count_to_num_list[count].append(num)
        
        for count, num_list in count_to_num_list.items():
            count_arr[count - 1] = num_list

        for i in range(n - 1, -1, -1):
            if k == 0: break
            if count_arr[i] != 0:
                for num in count_arr[i]:
                    if k > 0:
                        output.append(num)
                        k -= 1
        
        return output

                


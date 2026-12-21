class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
     
        colours =[0] * 3
        for i in range(len(nums)):
            colours[nums[i]] += 1
        counter = 0
        for i in range(0, 3):
            for j in range(colours[i]):
                nums[counter] = i
                counter += 1
      

        #the one pass solution is the two pointer solution 
        '''
        zero_pointer = 0
        two_pointer = len(nums) - 1
        count = 0
        while count <= two_pointer:
            if nums[count] == 0:
                temp = nums[count]
                nums[count] = nums[zero_pointer]
                nums[zero_pointer] = temp
                zero_pointer += 1
                count += 1
            elif nums[count] == 2:
                temp = nums[count]
                nums[count] = nums[two_pointer]
                nums[two_pointer] = temp
                two_pointer -= 1
            else:
                count += 1
            '''
        
        
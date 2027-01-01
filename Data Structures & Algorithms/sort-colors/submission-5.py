class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
     
        '''colours =[0] * 3
        for i in range(len(nums)):
            colours[nums[i]] += 1
        counter = 0
        for i in range(0, 3):
            for j in range(colours[i]):
                nums[counter] = i
                counter += 1'''

        zero_pos = 0
        two_pos = len(nums) - 1
        counter = 0
        #everything at and before the counter position should be in the right place considering the array in that range
        
        while (counter <= two_pos):
            if nums[counter] == 0:
                temp = nums[counter]
                nums[counter] = nums[zero_pos]
                nums[zero_pos] = temp
                zero_pos += 1
                counter += 1
            elif nums[counter] == 1:
                counter += 1
            else: #the counter is 2 
                temp = nums[counter]
                nums[counter] = nums[two_pos]
                nums[two_pos] = temp
                two_pos -= 1
      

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
        
        
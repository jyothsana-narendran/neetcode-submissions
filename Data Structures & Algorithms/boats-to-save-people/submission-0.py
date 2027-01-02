class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        #the limit has similar functionality to target 
        #[1,2,2,2,3]
        #[1,2,4, 5]
        boats = 0
        left = 0
        right = len(people) - 1
        people.sort() #this sorts in O(n) time 
        while right >= left:
            if people[right] == limit:
                boats += 1
                right -= 1
            elif people[right] + people[left] == limit:
                boats += 1
                left += 1
                right -= 1
            elif people[right] + people[left] >= limit: 
                #we want to decrement the right pointer
                #the current combo of left and right is an invalid boat 
                #and the right should be its own separate boat
                right -= 1
                boats += 1
            else:
                left += 1
                right -= 1
                boats += 1
        return boats



            
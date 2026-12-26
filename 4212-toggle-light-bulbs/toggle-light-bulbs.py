class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        stack=[]
        for i in bulbs:
            if bulbs.count(i)%2!=0:
                if i not in stack:

                    stack.append(i)
        stack.sort()       
        return stack        
        
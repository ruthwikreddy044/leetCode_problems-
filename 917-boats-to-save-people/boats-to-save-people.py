class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        s=0
        e=len(people)-1
        count=0
        while(s<=e):
            if people[s]+people[e] <=limit:
                s+=1
            count+=1
            e=e-1
        return count      


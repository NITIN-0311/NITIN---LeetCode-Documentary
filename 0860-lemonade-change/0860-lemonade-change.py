class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        changes = {20:0 , 10: 0, 5:0}

        def findChange(bal):
            for change in changes:
                while bal > 5 and changes[change] > 0 and (bal-change) >=5:
                    bal -= change
                    changes[change] -= 1
            return bal == 5
                 
        for bill in bills:
            if findChange(bill):
               changes[bill] += 1
            else:
                return False
        return True
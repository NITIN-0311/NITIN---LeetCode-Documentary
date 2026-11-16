class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        def compare(string):
            q = deque()
            pointer = 0 
            while pointer < len(string):
                if q and string[pointer] == '#':
                    q.pop()
                elif string[pointer]!='#':
                    q.append(string[pointer])
                pointer += 1
            return q

        return compare(s) == compare(t)
        
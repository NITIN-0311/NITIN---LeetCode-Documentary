class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        def compare(string):
            q = deque()
            pointer = 0 
            while pointer < len(string):
                if string[pointer]!='#':
                    q.append(string[pointer])
                elif q:
                    q.pop()
                pointer += 1
            return q

        return compare(s) == compare(t)
        
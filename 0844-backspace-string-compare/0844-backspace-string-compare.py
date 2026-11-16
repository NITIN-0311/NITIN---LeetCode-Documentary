class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s = s.lstrip('#')
        t = t.lstrip('#')

        s_queue = deque()
        t_queue = deque()
        pointer = 0 
        while pointer < len(s):
            if s_queue and s[pointer] == '#':
                s_queue.pop()
            elif s[pointer]!= '#':
                s_queue.append(s[pointer])
            pointer += 1
        
        pointer = 0

        while pointer < len(t):
            if t_queue and t[pointer] == '#':
                t_queue.pop()
            elif t[pointer]!= '#' :
                t_queue.append(t[pointer])
            pointer += 1
        print("t ",t_queue)
        print("s ",s_queue)
        return s_queue == t_queue 
        
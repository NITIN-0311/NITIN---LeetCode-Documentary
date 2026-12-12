class Solution:
    def countSegments(self, s: str) -> int:
        if s.strip() == '':
            return 0

        segments = 1

        for index, char in enumerate(s.strip()):
            if char == ' ' :
                print(f'{index+1 < len(s.strip())} and {s.strip()[index+1].isspace()}')
                if index+1 < len(s.strip()) and s.strip()[index+1].isspace():#s.strip()[index+1] == ' ':
                    continue
                else:
                    segments += 1

        return segments
            
        
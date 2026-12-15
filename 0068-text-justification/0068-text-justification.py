class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        
        para = []

        i = 0

        def required_line_width(line_width,current_line,i):
            return line_width + len(current_line)+len(words[i]) <= maxWidth

        while i < len(words):
            j = i

            line_length = 0
            current_line = []

            while j < len(words) and required_line_width(line_length,current_line,j):

                required_width = line_length + len(words[j]) + len(current_line)                
                line_length += len(words[j])
                current_line.append(words[j])                                
                j += 1

            if j == len(words) : 
                last_line = ' '.join(current_line)
                spaces = ' ' * (maxWidth - len(last_line)) 
                para.append((last_line+spaces))
                return para

            if len(current_line) == 1:
                line = ' '.join(current_line)
                spaces = ' ' * (maxWidth - len(line)) 
                para.append((line+spaces))
            else:
                white_space_len = maxWidth - line_length 

                spaces = white_space_len // (len(current_line)-1)
                extra_spaces = white_space_len % (len(current_line)-1)

                line = current_line[0]

                for k in range(i+1, j):
                    space = spaces + (1 if extra_spaces > 0 else 0)
                    line +=  (space * ' ') + words[k]
                    extra_spaces -= 1

                para.append(line)
            i = j
        return para


            

            

            

            


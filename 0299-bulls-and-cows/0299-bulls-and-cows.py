class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls , cows = 0, 0
        prev_guess = {}
        unguessed_secret = {}
        
        for i in range(len(guess)):
            if guess[i] == secret[i]:
                bulls += 1
            else:
                char = guess[i]                
                prev_guess[char] = prev_guess.get(char,0)+1 
                unguessed_secret[secret[i]] = unguessed_secret.get(secret[i],0)+1

                if secret[i] in prev_guess and prev_guess[secret[i]] > 0:
                    print("prev_guess ",i)
                    cows += 1
                    prev_guess[secret[i]] -= 1
                    unguessed_secret[secret[i]] -= 1
                if char in unguessed_secret and unguessed_secret[char] > 0:
                    print("unguessed_secret ",i)
                    cows += 1
                    unguessed_secret[char] -= 1
                    prev_guess[char] -= 1

                    
        return f'{bulls}A{cows}B'


        
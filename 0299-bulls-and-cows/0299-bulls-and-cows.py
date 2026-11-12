class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls , cows = 0, 0
        prev_guess = {}
        unguessed_secret = {}
        
        for i in range(len(guess)):
            if guess[i] == secret[i]:
                bulls += 1
            else:               
                prev_guess[guess[i]] = prev_guess.get(guess[i],0)+1 
                unguessed_secret[secret[i]] = unguessed_secret.get(secret[i],0)+1

                if secret[i] in prev_guess and prev_guess[secret[i]] > 0:
                    cows += 1
                    prev_guess[secret[i]] -= 1
                    unguessed_secret[secret[i]] -= 1
                if guess[i] in unguessed_secret and unguessed_secret[guess[i]] > 0:
                    cows += 1
                    unguessed_secret[guess[i]] -= 1
                    prev_guess[guess[i]] -= 1
                    
        return f'{bulls}A{cows}B'


        
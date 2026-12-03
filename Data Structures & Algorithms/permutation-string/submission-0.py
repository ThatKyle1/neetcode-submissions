class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        s1Letters = {}

        for letter in s1:
            s1Letters[letter] = s1Letters.get(letter, 0) + 1
        # get count for letter

        s2LetterWindow = {}

        l = 0 

        for r in range(0, len(s2)):
            while ((r-l) > (len(s1) - 1)):
                s2LetterWindow[s2[l]] -= 1               
                if s2LetterWindow[s2[l]] == 0:
                    del s2LetterWindow[s2[l]]  
                l += 1
            
            s2LetterWindow[s2[r]] = s2LetterWindow.get(s2[r], 0) + 1
            if s1Letters == s2LetterWindow:
                return True
        
        return False

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): # Since string len are not equal, they cant be anagrams - Early exit
            return False

        count = {} # init the freq dict
        for char in s:
            count[char] = count.get(char,0) + 1 # Increment the count while searching thru the string s
        for char in t:
            if char not in count or count[char] == 0:
                return False
            count[char] -= 1 # Decrement each time char is found, if the value of that char reaches zero, then it means we have extra
        return True
        

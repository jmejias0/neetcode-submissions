class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = {}

        for word_str in strs:
            new_word = "".join(sorted(word_str))
            if new_word in anagram:
                anagram[new_word].append(word_str)
            else:
                anagram[new_word] = [word_str]
        
        return(list(anagram.values()))


            
            
            
            

                
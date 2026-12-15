class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups={}#start the dict - here we want {sorted:[list of original]}
        for word in strs:
            key = "".join(sorted(word))
            groups[key] = groups.get(key,[]) + [word]
        return list(groups.values())
            



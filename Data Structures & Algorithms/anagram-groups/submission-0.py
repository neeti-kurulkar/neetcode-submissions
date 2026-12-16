class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_dict = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in sorted_dict.keys():
                sorted_dict[key] = [s]
            else:
                sorted_dict[key].append(s)

        output = []
        for k, v in sorted_dict.items():
            output.append(v)
        
        return output


        
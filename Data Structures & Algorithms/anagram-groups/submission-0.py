class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Hash map to store sorted string as key and list of anagrams as value
        hash_map = {}
        
        # Iterate through each string in the input array
        for s in strs:
            # Sort the string to get the canonical key
            sorted_s = ''.join(sorted(s))
            
            # Check if the key exists in the hash map
            if sorted_s in hash_map:
                # If mapped, store in the same list
                hash_map[sorted_s].append(s)
            else:
                # If not, add a new entry with this string
                hash_map[sorted_s] = [s]
        
        # Return all the grouped anagrams as a list of lists
        return list(hash_map.values())
class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        # Check if all 26 letters are present
        # Time: O(n), Space: O(1) - set max 26 chars
        return len(set(sentence)) == 26
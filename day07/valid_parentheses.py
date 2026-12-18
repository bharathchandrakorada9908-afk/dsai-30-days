class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        mapping={")":"(","]":"[","}":"{"}
        for char in s:
            if char in mapping:
                if len(stack)>0:
                    top_element=stack.pop()
                else:
                    top_element="#"
                if mapping[char]!=top_element:
                    return False
            else:
                stack.append(char)

        return len(stack)==0

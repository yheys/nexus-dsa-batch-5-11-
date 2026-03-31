class Solution:
    def interpret(self, command: str) -> str:
        i= 0
        result=[]
        while i<=len(command)-1:
            if command[i]=="(":
                if command[i+1]==")":
                    result.append("o")
                    i+=2
                else:
                    result.append(command[i+1])
                    result.append(command[i+2])
                    i+=4
            else:
                result.append(command[i])
                i+=1
        return "".join(result)



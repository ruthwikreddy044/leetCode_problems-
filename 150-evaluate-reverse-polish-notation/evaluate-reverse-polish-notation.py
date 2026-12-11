class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        s="+-*/"
        for i in tokens:
            if i not in s:
                i=int(i)
                stack.append(i)
                 
            elif i=='+':
                a=stack.pop()
                b=stack.pop()
                add=b+a
                stack.append(add)
                
            elif i=='-':
                a=stack.pop()
                b=stack.pop()
                sub=b-a
                stack.append(sub)
                

            elif i=='/':
                a=stack.pop()
                b=stack.pop()
                div=int(b/a)
                stack.append(div)
                print(stack) 

            elif i=='*':
                a=stack.pop()
                b=stack.pop()
                mul=b*a
                stack.append(mul) 
                print(stack) 
                           

        return stack[0]  
        
# conditions
# ) must equal current number of (
# ( must reach n before )
# number of ( & ) must eventually equal n

# given a string s 

# base case:
#   if number of ')' equals n
#       return [s]

# option 1: 
#   if number of '(' is < n:
#       generate '('
#
# option 2:
#   if number of ')' < '(':
#       generate ')'

def generateParenthesis(n, s = "",  num_open = 0, num_close = 0):
    if num_close == n:
        return [s]

    output = []
    if num_open < n:
         output.extend(
             generateParenthesis(n, s + "(", num_open + 1, num_close)
        )
    
    if num_close < num_open:
        output.extend(
            generateParenthesis(n, s + ")", num_open, num_close + 1)
        )
    
    return output


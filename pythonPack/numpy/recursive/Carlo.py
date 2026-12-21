import sys, tokenize, io; # do not edit this line or add imports;
# add your code below, but NO IMPORTS; some code is there as a start, feel free to edit or remove it if you want:



"""
Legenda convention
An instance return values are:
True, index_marker, True, "Ok" --> Result, current_index, WasIn(verify if its step in) and message
"""

def parse_AlphaNum(next_token, token_index_marker, rules_marker):
    # a = [next_token.isalnum()]
    while True:
        match rules_marker:
            case 0:
             if token_index_marker < len(next_token):
                 sub_next_token = next_token[token_index_marker][1:]
                 if sub_next_token.isalnum():
                     token_index_marker+=1
                     return True, token_index_marker, True, "ok"
                 else:
                     return False, token_index_marker, False, f'{next_token} is not alphanumeric'
             else:
                 return False, token_index_marker, False, "expect an operator"

def parse_Identifier(next_token, token_index_marker, rules_marker):
    # a =  ["_", parse_AlphaNum (next_token)]
    while True:
        match rules_marker:
            case 0:
                if token_index_marker < len(next_token):
                        if next_token[token_index_marker] != "":
                                        if next_token[token_index_marker][0]== "_":
                                                result, token_index_marker, was_in, message = parse_AlphaNum(next_token, token_index_marker, 0)
                                                if result:
                                                    return True, token_index_marker, True, "ok"
                                                else:
                                                    return False,token_index_marker, True, "error"
                                        else:
                                            return False, token_index_marker, False, f' is not containing _'
                        else:
                            return False, token_index_marker, False, "ok"
                else:
                     return False, token_index_marker, False, "expect an operator"


def parse_Sign(next_token, token_index_marker, next_rules):
    # a = ["+"]
    # b = ["-"]
    while True:
        match next_rules:
            case 0:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "+":
                        token_index_marker += 1
                        return True, token_index_marker, True, "ok"
                    else:
                        next_rules += 1
                else:
                    return False, token_index_marker, False, "expect an operator"


            case 1:
                if token_index_marker < len(next_token):
                     if next_token[token_index_marker] == "-":
                         token_index_marker += 1
                         return True, token_index_marker, True, "ok"
                     else:
                         return False, token_index_marker, False, f' is not containing +  - '
                else:
                    return False, token_index_marker, False, "expect an operator"


def parse_Digits(next_token, token_index_marker, next_rules):
    while True:
        match next_rules:
            case 0:
                try:
                    if token_index_marker < len(next_token):
                        if  float(next_token[token_index_marker]) >=0:
                            token_index_marker+=1
                            return True, token_index_marker, True, "ok"
                        else:
                            return False, token_index_marker, False, "is not a float unsigned number"
                    else:
                        return True, token_index_marker, False, "ok"
                except ValueError:
                    return False, token_index_marker,  False, "is not a number"


def parse_Number(next_token, token_index_marker, next_rules):
    # a = [parse_Sign(next_token). parse_Digits(next_token)]
    # c = [parse_Digits(next_token)]
    while True:
        match next_rules:
            case 0:
                result, token_index_marker,  was_in, message = parse_Sign(next_token, token_index_marker, 0)
                if result:
                        result, token_index_marker, was_in, message = parse_Digits(next_token, token_index_marker, 0)
                        if result:
                            return True, token_index_marker, True, "ok"
                        else:
                            return False, token_index_marker, True, message
                else:
                    if was_in:
                        return False, token_index_marker, True, message
                    else:
                        next_rules += 1

            case 1:
                    result, token_index_marker,was_in, message = parse_Digits(next_token, token_index_marker, 0)
                    if result:
                        return True, token_index_marker, True, "ok"
                    else:
                        return False, token_index_marker, False, message


def parse_Factor(next_token, token_index_marker, next_rules):
    # a = [parse_Identifier(next_token)]
    # b = [parse_Number(next_token)]
    # c = ["(", parse_Expr(next_token),")"]
    while True:
        match next_rules:
            case 0:
                result, token_index_marker,  was_in, message = parse_Identifier(next_token, token_index_marker, 0)
                if result:
                    return True, token_index_marker, True, "ok"
                else:
                    if was_in:
                        return False, token_index_marker, was_in, message
                    else:
                        next_rules += 1

            case 1:
                result, token_index_marker, was_in, message = parse_Number(next_token, token_index_marker, 0)
                if result:
                    return True, token_index_marker,  True, "ok"
                else:
                    if was_in:
                        return False, token_index_marker, True, message
                    else:
                     next_rules += 1

            case 2:
                if token_index_marker < len(next_token):
                     if next_token[token_index_marker] == "(":
                         token_index_marker += 1
                         # HERE
                         result, token_index_marker, was_in, message = parse_Expr(next_token, token_index_marker, 0)
                         if result:
                                 if token_index_marker < len(next_token):
                                         if next_token[token_index_marker] == ")":
                                             token_index_marker += 1
                                             return True, token_index_marker, True, "ok"
                                         else:
                                             return False, token_index_marker, False, "is not have )"
                                 return False, token_index_marker, True, "ok"
                         else:
                             return False, token_index_marker, False, message
                     else:
                         return False, token_index_marker, False,  "is not have ("
                else:
                    return False, token_index_marker, False, "expect an operator"
def parse_TermTail(next_token, token_index_marker, next_rules):
    # a = ["*", parse_Factor(next_token),parse_TermTail(next_token)]
    # d = ["/",parse_Factor(next_token),parse_TermTail(next_token)]
    # g = [""]
    was_in = False
    while True:
        match next_rules:
            case 0:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "*":
                        token_index_marker += 1
                        result, token_index_marker, was_in, message = parse_Factor(next_token, token_index_marker, 0)
                        if result:
                            result, token_index_marker, was_in, message = parse_TermTail(next_token, token_index_marker, 0)
                            if result:
                                return True, token_index_marker, True, "ok"
                        else:
                            return False, token_index_marker, False, message
                    else:
                        if  was_in:
                            return True, token_index_marker, True, "ok"

                        else:
                            next_rules += 1
                else:
                    return True, token_index_marker, False, "ok"
            case 1:
                if token_index_marker < len(next_token):
                        if next_token[token_index_marker] == "/":
                            token_index_marker += 1
                            result, token_index_marker, was_in, message = parse_Factor(next_token, token_index_marker, 0)
                            if result:
                                result, token_index_marker, was_in, message = parse_TermTail(next_token, token_index_marker, 0)
                                if result:
                                    return True, token_index_marker, True, "ok"
                                else:
                                    return False, token_index_marker, True,  message
                            else:
                                return False, token_index_marker, True, message
                        else:
                            if was_in:
                                return True, token_index_marker, True, "ok"
                            else:
                             next_rules += 1
                else:
                    return True, token_index_marker, False, "ok"
            case 2:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "":
                        return True, token_index_marker, True, "ok"
                    else:
                        return "False", token_index_marker, True, "does not contain empty string"
                else:
                    return True, token_index_marker, False, "ok"



def parse_Term(next_token, token_index_marker, next_rules):
    # a = [parse_Factor(next_token),parse_TermTail(next_token)]

    while True:
        match next_rules:
            case 0:
                result, token_index_marker, was_in, message = parse_Factor(next_token, token_index_marker, 0)
                if result:
                    result, token_index_marker, was_in, message = parse_TermTail(next_token, token_index_marker, 0)
                    if result:
                        return True, token_index_marker, True, "ok"
                    else:
                        return False, token_index_marker, True,  message
                else:
                    return False, token_index_marker, was_in, message



def parse_ExprTail(next_token, token_index_marker, next_rules):
    # a = ["+", parse_Term(next_token),parse_ExprTail(next_token)]
    # d = ["-" ,parse_Term(next_token),parse_ExprTail(next_token)]
    # g = ["+",parse_Expr]
    # i = [""]
    was_in = False
    while True:
        match next_rules:
            case 0:
                if token_index_marker < len(next_token):
                     if next_token[token_index_marker] == "+":
                         token_index_marker += 1
                         result, token_index_marker, was_in, message = parse_Term(next_token, token_index_marker, 0)
                         if result:
                             result, token_index_marker, was_in, message = parse_ExprTail(next_token, token_index_marker, 0)
                             if result:
                                return True, token_index_marker, True, "ok"
                             else:
                                 return False, token_index_marker, True,  message
                         else:
                             if  was_in:
                                 return result, token_index_marker, was_in, message
                             else:
                                 next_rules += 1
                     else:
                         if  was_in:
                             return True, token_index_marker, True, "ok"
                         else:
                             next_rules += 1
                else:
                    return True, token_index_marker, False, "ok"

            case 1:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "-":
                        token_index_marker += 1
                        result, token_index_marker, was_in, message = parse_Term(next_token, token_index_marker, 0)
                        if result:
                                result, token_index_marker,  was_in, message = parse_ExprTail(next_token, token_index_marker, 0)
                                if result:
                                    return True, token_index_marker, True, "ok"
                                else:
                                    return False, token_index_marker, True,  message
                        else:
                            return False, token_index_marker, was_in,  message
                    else:
                        if  was_in:
                            return True, token_index_marker, was_in, "ok"
                        else:
                            next_rules += 1
                else:
                    return True, token_index_marker, False, "ok"

            case 2:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "+":
                        token_index_marker += 1
                        result, token_index_marker, was_in, message = parse_Expr(next_token, token_index_marker, 0)
                        if result:
                            return True, token_index_marker, True, "ok"
                        else:
                            return False, token_index_marker, False,  message
                    else:
                        if  was_in:
                            return True, token_index_marker, True, "ok"
                        else:
                            next_rules += 1
                return True, token_index_marker, False, "ok"
            case 3:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "":
                        return True, token_index_marker, True, "ok"
                    else:
                        return "False", token_index_marker, True, "does not contain empty string"

                else:
                    return True, token_index_marker, False, "ok"




def parse_Expr(next_token, token_index_marker, next_rules):
    # a = [parse_Term(next_token),parse_ExprTail (next_token)]

    while True:
        match next_rules:
            case 0:
                result, token_index_marker, was_in,  message = parse_Term(next_token, token_index_marker, 0)
                if result:
                    result, token_index_marker, was_in, message = parse_ExprTail(next_token, token_index_marker, 0)
                    if result:
                        return True, token_index_marker, True, "ok"
                    else:
                        return False, token_index_marker, True,  message
                else:
                    return False, token_index_marker,was_in, message

def parse_Assignment(next_token, token_index_marker, next_rules):
    # a = [parse_Identifier(next_token),"=",parse_Expr(next_token),";"]

    while True:
        match next_rules:
            case 0:
                result, token_index_marker, was_in, message = parse_Identifier(next_token, token_index_marker, 0)
                if result:
                    if token_index_marker < len(next_token):
                        if next_token[token_index_marker]== "=":
                                token_index_marker += 1
                                result, token_index_marker,  was_in, message = parse_Expr(next_token, token_index_marker, 0)
                                if result:
                                        if token_index_marker < len(next_token):
                                            if next_token[token_index_marker] == ";":
                                                token_index_marker += 1
                                                return True, token_index_marker,  True, "ok"
                                            else:
                                                return False, token_index_marker, True,  "is not have ;"
                                        else:
                                            return False, token_index_marker, True, "expect an operator"
                                else:
                                    return False, token_index_marker,  True,  message
                        else:
                          return False, token_index_marker,  False,  "is not have ="
                    else:
                        return True, token_index_marker, False, "expect an operator"
                else:
                    return False, token_index_marker,  was_in, message




def parse_RelOp(next_token, token_index_marker, next_rules):
    # a = ["=="]
    # b = ["!="]
    # c = ["<"]
    # d = ["<="]

    while True:
        match next_rules:
          case 0:
              if token_index_marker < len(next_token):
                  if next_token[token_index_marker] == "==":
                      token_index_marker+=1
                      return True, token_index_marker, True, "ok"
                  else:
                      next_rules += 1
              else:
                  return False, token_index_marker, False, "expect an operator"

          case 1:
              if token_index_marker < len(next_token):
                  if next_token[token_index_marker] == "!=":
                      token_index_marker += 1
                      return True, token_index_marker, True, "ok"
                  else:
                        next_rules += 1
              else:
                return False, token_index_marker, False, "expect an operator"

          case 2:
              if token_index_marker < len(next_token):
                  if next_token[token_index_marker] == "<":
                      token_index_marker += 1
                      return True, token_index_marker, True, "ok"
                  else:
                          next_rules += 1
              else:
                  return False, token_index_marker, False, "expect an operator"

          case 3:
              if token_index_marker < len(next_token):
                  if next_token[token_index_marker] == "<=":
                    token_index_marker += 1
                    return True, token_index_marker, True, "ok"
                  else:
                        return False, token_index_marker, False,  "is not have <="
              else:
                  return False, token_index_marker, False, "expect an operator"





def parse_Condition(next_token, token_index_marker, next_rules):
    # a = [parse_Expr(next_token),parse_RelOp(next_token), parse_Expr(next_token)]

    while True:
        match next_rules:
            case 0:
                    result, token_index_marker, was_in, message = parse_Expr(next_token, token_index_marker, 0)
                    if result:
                        result, token_index_marker, was_in, message = parse_RelOp(next_token, token_index_marker, 0)
                        if result:
                                result, token_index_marker, was_in,  message = parse_Expr(next_token, token_index_marker,0)
                                if result:
                                    return True, token_index_marker, True, "ok"
                                else:
                                    return False, token_index_marker, True, message
                        else:
                            return False, token_index_marker, True, message

                    else:
                        return False, token_index_marker, was_in, message



def parse_WhileLoop(next_token, token_index_marker, next_rules):
    # a = ["while","(" ,parse_Condition(next_token), "{", parse_StmtList(next_token), "}"]
    while True:
        # # <WhileLoop> ::= "while" "(" <Condition> ")" "{" <StmtList> "}"
        match next_rules:
            case 0:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker] == "while":
                            token_index_marker += 1
                            if token_index_marker < len(next_token):
                                if next_token[token_index_marker] == "(":
                                        token_index_marker += 1
                                        result, token_index_marker, was_in,  message = parse_Condition(next_token, token_index_marker, 0)
                                        if result:
                                                if token_index_marker < len(next_token):
                                                        if next_token[token_index_marker] == ")":
                                                                token_index_marker += 1
                                                                if token_index_marker < len(next_token):
                                                                        if next_token[token_index_marker] == "{":
                                                                                        token_index_marker += 1
                                                                                        result, token_index_marker, was_in,  message = parse_StmtList(next_token, token_index_marker, 0)
                                                                                        if result:
                                                                                                if next_token[token_index_marker] == "}":
                                                                                                    token_index_marker += 1
                                                                                                    return True, token_index_marker,  True,  "ok"
                                                                                                else:
                                                                                                    return False, token_index_marker, True, "is not contain }"
                                                                                        else:
                                                                                            return False, token_index_marker,  True, message
                                                                        else:
                                                                            return False, token_index_marker, True,  "is not contains {"
                                                                else:
                                                                    return False, token_index_marker, True, "expect an operator"
                                                        else:
                                                            return False, token_index_marker, True,  "is not contain )"
                                                else:
                                                    return False, token_index_marker, True, "expect an operator"
                                        else:
                                            return False, token_index_marker, True,  message
                                else:
                                    return False, token_index_marker, True,  "miss ("
                            else:
                                return False, token_index_marker, True, "expect an operator"
                    else:
                        return False, token_index_marker, False,  "not contains while"
                else:
                    return False, token_index_marker, False, "expect an operator"


def parse_Stmt(next_token, token_index_marker, next_rules):
    # a = [parse_Assignment(next_token)]
    # b = [parse_WhileLoop(next_token)]
    # c = ["break", ";"]

    while True:
        match next_rules:
            case 0:
                result, token_index_marker, was_in, message = parse_Assignment(next_token, token_index_marker, 0)
                if result:
                    return result, token_index_marker,True,  message
                else:
                    if was_in:
                        return result, token_index_marker, True,  message
                    else:
                        next_rules += 1

            case 1:
                 result, token_index_marker, was_in,  message = parse_WhileLoop(next_token, token_index_marker, 0)
                 if result:
                    return result, token_index_marker, True, message
                 else:
                     # MANAGE ERROR
                     if was_in:
                         return result, token_index_marker, True, message
                     else:
                         next_rules += 1
            case 2:
                if token_index_marker < len(next_token):
                    if next_token[token_index_marker]=='break' :
                        token_index_marker+=1
                        if next_token[token_index_marker]== ";":
                            token_index_marker += 1
                            return True, token_index_marker, True, "ok"
                        else:
                            return False, token_index_marker, True,  "is not contain ;"
                    else:
                        return False, token_index_marker, False, "is not contain break"

                else:
                    return False, token_index_marker, False, "expect an operator"


def parse_StmtList(next_token, token_index_marker, next_rules):
     # a = [parse_Stmt(next_token),parse_StmtList(next_token)]
     # b = [""]

     while True:
         match next_rules:
             case 0:
                 result, token_index_marker, was_in,   message  = parse_Stmt(next_token, token_index_marker, 0)
                 if result:
                     result, token_index_marker, was_in,  message =  parse_StmtList(next_token, token_index_marker, 0)
                     if result:
                         return  result, token_index_marker, True, message
                     else:
                         return False, token_index_marker,  True,  message
                 else:
                     if  was_in:
                         return result, token_index_marker, True,  message
                     else:
                         next_rules += 1

             case 1:
                 if token_index_marker < len(next_token):
                     if next_token[token_index_marker] != "":
                         return True, token_index_marker, True, "ok"
                     elif len(next_token) == 1 and next_token[0] == "":
                        return True, token_index_marker, True,  "ok"
                     else:
                         return False, token_index_marker, True, "additional empty"
                 else:
                     return True, token_index_marker, True, "ok"


srcFile=sys.argv[1];
with tokenize._builtin_open(srcFile, 'rb') as f:
    tokList=list(tokenize.tokenize(f.readline))
    print(tokList)
    for x in tokList:
        print(x)
    list_token = [item.string
        for item in tokList
        if item.type not in (
            tokenize.ENCODING,
            tokenize.ENDMARKER,
            tokenize.NEWLINE,
            tokenize.NL,
            tokenize.INDENT,
            tokenize.DEDENT)
    ]


    print(list_token)
    result_parse, current_index, rules_apply, final_message  = parse_StmtList(list_token, 0, 0)
    if final_message == "ok" :
        print(final_message, len(list_token), " ", current_index)
    else:
        print(f' {final_message} at index {current_index} but it contains {list_token[current_index]}')
    index = 0
    verify = True




import sys, tokenize, io; # do not edit this line or add imports;

from pygments.unistring import cats

# add your code below, but NO IMPORTS; some code is there as a start, feel free to edit or remove it if you want:
# txt.isalnum() https://www.w3schools.com/python/ref_string_isalnum.asp
# FLOATING POINT
# <AlphaNum> matches any non-empty alpha-numerical string string a,b, 1
# AN INPUT MUST BE ALWAYS A TERMINAL
# while <Condition> {
# "}
# CREATE A FUNCTION FOR PRODUCTION RULE

# while <Condition> {
# }

# <StmtList> ::= <Stmt> <StmtList> | ""
# <Stmt> ::= <Assignment> | <WhileLoop> | "break" ";"
# <Assignment> ::= <Identifier> "=" <Expr> ";"
# <WhileLoop> ::= "while" "(" <Condition> ")" "{" <StmtList> "}"
# <Condition> ::= <Expr> <RelOp> <Expr>
# <RelOp> ::= "==" | "!=" | "<" | "<="
# <Expr> ::= <Term> <ExprTail>
# <ExprTail> ::= "+" <Term> <ExprTail> | "-" <Term> <ExprTail> | "+" <Expr> | ""
# <Term> ::= <Factor> <TermTail>
# <TermTail> ::= "*" <Factor> <TermTail> | "/" <Factor> <TermTail> | ""
# <Factor> ::= <Identifier> | <Number> | "(" <Expr> ")"
# <Identifier> ::= "_" <AlphaNum>
# <Number> ::= <Sign> <Digits> | <Digits>
# <Sign> ::= "+" | "-"
# SYMBOL T OR NOT T N
# VERIFY HOW TO SPEED UP THE SEARCH OF THE TERMINAL F.I i HAVE WHILE
# "<+"
""""
1. VERIFY HOW TO SPEED UP THE SEARCH OF THE TERMINAL F.I i HAVE WHILE?
2. "" ? WHat is this symbol?
3. How to recognize the end of the string 
4. New line is character? 
5. How I can see the order? i CANNOT GENERATED IN ADVANCED THE ORDER
"""


def parse_AlphaNum(next_token, index_next_token, next_rules):
    # Any
    # a = [next_token.isalnum()]
    while True:
        match next_rules:
            case 0:
             if next_token.isalnum():
                 index_next_token += 1
                 return True, index_next_token, next_rules, "ok"
             else:
                 return False, index_next_token, -1, f'{next_token} is not AlphaNum'







def parse_Identifier(next_token, index_next_token, next_rules):
    # a =  ["_", parse_AlphaNum (next_token)]
    while True:
        match next_rules:
            case 0:
                if next_token[index_next_token][0]== "_":
                    build = next_token[index_next_token][1:]
                    result, index_next_token, next_r, message = parse_AlphaNum(build, index_next_token, 0)
                    if result:
                        return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1, message
                else:
                    return False, index_next_token, -1, f'{next_token[index_next_token][0]} is not contains _'



    pass


def parse_Sign(next_token, index_next_token, next_rules):
    # a = ["+"]
    # b = ["-"]
    while True:
        match next_rules:
            case 0:
                if next_token[index_next_token] == "+":
                    index_next_token += 1
                    return True, index_next_token, next_rules, "ok"
                else:
                   next_rules+=1
            case 1:
                 if next_token[index_next_token] == "-":
                     index_next_token += 1
                     return True, index_next_token, next_rules, "ok"
                 else:
                     return False, index_next_token, -1, f' {next_token[index_next_token]} is not contain -'


def parse_Digits(next_token, index_next_token, next_rules):
    while True:
        match next_rules:
            case 0:
                try:
                    if  float(next_token[index_next_token]) >=0:
                        index_next_token+=1
                        return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1, f'{next_token[index_next_token]} is non a positive float'
                except ValueError:
                    return False, index_next_token, -1, f'{next_token[index_next_token]} is not a float '


def parse_Number(next_token, index_next_token, next_rules):
    # a = [parse_Sign(next_token). parse_Digits(next_token)]
    # c = [parse_Digits(next_token)]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, message = parse_Sign(next_token, index_next_token, 0)
                if result:
                        result, index_next_token, next_r, message = parse_Digits(next_token, index_next_token, 0)
                        if result:
                            return True, index_next_token, next_rules, "ok"
                        else:
                            return False, index_next_token, -1, message
                else:
                    next_rules += 1
            case 1:
                    result, index_next_token, next_r, message = parse_Digits(next_token, index_next_token, 0)
                    if result:
                        return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1, message


def parse_Factor(next_token, index_next_token, next_rules):
    # a = [parse_Identifier(next_token)]
    # b = [parse_Number(next_token)]
    # c = ["(", parse_Expr(next_token),")"]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, message = parse_Identifier(next_token, index_next_token, 0)
                if result:
                    return True, index_next_token, next_rules, "ok"
                else:
                    next_rules+=1
            case 1:
                result, index_next_token, next_r, message = parse_Number(next_token, index_next_token, 0)
                if result:
                    return True, index_next_token, next_rules, "ok"
                else:
                    next_rules += 1
            case 2:
                 if next_token[index_next_token] == "(":
                     index_next_token += 1
                     # HERE
                     result, index_next_token, next_r, message = parse_Expr(next_token, index_next_token, 0)
                     if result:
                         if next_token[index_next_token] == ")":
                             index_next_token += 1
                             return True, index_next_token, next_rules, "ok"
                         else:
                             return False, index_next_token, -1, f'{next_token[index_next_token]} is not )'
                     else:
                         return False, index_next_token, -1, message
                 else:
                     return False, index_next_token, -1, f'{next_token[index_next_token]} is not ('

def parse_TermTail(next_token, index_next_token, next_rules):
    # a = ["*", parse_Factor(next_token),parse_TermTail(next_token)]
    # d = ["/",parse_Factor(next_token),parse_TermTail(next_token)]
    # g = [""]
    while True:
        match next_rules:
            case 0:
                if next_token[index_next_token] == "*":
                    index_next_token += 1
                    result, index_next_token, next_r, message = parse_Factor(next_token, index_next_token, 0)
                    if result:
                        result, index_next_token, next_r, message = parse_TermTail(next_token, index_next_token, 0)
                        if result:
                            return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1, message
                else:
                    next_rules += 1
            case 1:
                if next_token[index_next_token] == "/":
                    index_next_token += 1
                    result, index_next_token, next_r, message = parse_Factor(next_token, index_next_token, 0)
                    if result:
                        result, index_next_token, next_r, message = parse_TermTail(next_token, index_next_token, 0)
                        if result:
                            return True, index_next_token, next_rules, "ok"
                        else:
                            return False, index_next_token, -1, message
                    else:
                        return False, index_next_token, -1, message
                else:
                    next_rules += 1
            case 2:
                    return True, index_next_token, next_rules, "ok"



def parse_Term(next_token, index_next_token, next_rules):
    # a = [parse_Factor(next_token),parse_TermTail(next_token)]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, message = parse_Factor(next_token, index_next_token, 0)
                if result:
                    result, index_next_token, next_r, message = parse_TermTail(next_token, index_next_token, 0)
                    if result:
                        return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1,  message
                else:
                    return False, index_next_token, -1, message



def parse_ExprTail(next_token, index_next_token, next_rules):
    # a = ["+", parse_Term(next_token),parse_ExprTail(next_token)]
    # d = ["-" ,parse_Term(next_token),parse_ExprTail(next_token)]
    # g = ["+",parse_Expr]
    # i = [""]
    while True:
        match next_rules:
            case 0:
                 if next_token[index_next_token] == "+":
                     index_next_token += 1
                     result, index_next_token, next_r, message = parse_Term(next_token, index_next_token, 0)
                     if result:
                         result, index_next_token, next_r, message = parse_ExprTail(next_token, index_next_token, 0)
                         if result:
                            return True, index_next_token, next_rules, "ok"
                         else:
                             return False, index_next_token, -1, message
                     else:
                         next_rules += 1
                 else:
                     next_rules+=1
            case 1:
                    if next_token[index_next_token] == "-":
                        index_next_token += 1
                        result, index_next_token, next_r, message = parse_Term(next_token, index_next_token, 0)
                        if result:
                                result, index_next_token, next_r, message = parse_ExprTail(next_token, index_next_token, 0)
                                if result:
                                    return True, index_next_token, next_rules, "ok"
                                else:
                                    return False, index_next_token, -1, message
                        else:
                            return False, index_next_token, -1, "error"
                    else:
                        next_rules += 1

            case 2:
                    if next_token[index_next_token] == "+":
                        index_next_token += 1
                        result, index_next_token, next_r, message = parse_Expr(next_token, index_next_token, 0)
                        if result:
                            return True, index_next_token, next_rules, "ok"
                        else:
                            return False, index_next_token, -1, "error"
                    else:
                        next_rules += 1

            case 3:
                    return True, index_next_token, next_rules, "ok"



def parse_Expr(next_token, index_next_token, next_rules):
    # a = [parse_Term(next_token),parse_ExprTail (next_token)]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, message = parse_Term(next_token, index_next_token, 0)
                if result:
                    result, index_next_token, next_r, message = parse_ExprTail(next_token, index_next_token, 0)
                    if result:
                        return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1, "error"
                else:
                    return False, index_next_token, -1, "error"

def parse_Assignment(next_token, index_next_token, next_rules):
    # a = [parse_Identifier(next_token),"=",parse_Expr(next_token),";"]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, message = parse_Identifier(next_token, index_next_token, 0)
                if result:
                    if next_token[index_next_token]== "=":
                            index_next_token += 1
                            result, index_next_token, next_r, message = parse_Expr(next_token, index_next_token, 0)
                            if result:
                                    if next_token[index_next_token] == ";":
                                        index_next_token += 1
                                        return True, index_next_token, next_rules, "ok"
                                    else:
                                        return False, index_next_token, -1, "error"
                            else:
                                return False, index_next_token, -1, "error"
                    else:
                      return False, index_next_token, -1, "error"
                else:
                    return False, index_next_token, -1, "error"




def parse_RelOp(next_token, index_next_token, next_rules):
    # a = ["=="]
    # b = ["!="]
    # c = ["<"]
    # d = ["<="]
    while True:
        match next_rules:
          case 0:
              if next_token[index_next_token] == "==":
                  index_next_token+=1
                  return True, index_next_token, next_rules, "ok"
              else:
                  next_rules+=1
          case 1:
              if next_token[index_next_token] == "!=":
                  index_next_token += 1
                  return True, index_next_token, next_rules, "ok"
              else:
                  next_rules += 1
          case 2:
              if next_token[index_next_token] == "<":
                  index_next_token += 1
                  return True, index_next_token, next_rules, "ok"
              else:
                  next_rules += 1

          case 3:
            if next_token[index_next_token] == "<=":
                index_next_token += 1
                return True, index_next_token, next_rules, "ok"
            else:
                return False, index_next_token, -1, "error"





def parse_Condition(next_token, index_next_token, next_rules):
    # a = [parse_Expr(next_token),parse_RelOp(next_token), parse_Expr(next_token)]
    while True:
        match next_rules:
            case 0:
                    result, index_next_token, next_r, message = parse_Expr(next_token, index_next_token, 0)
                    if result:
                        result, index_next_token, next_r, message = parse_RelOp(next_token, index_next_token, 0)
                        if result:
                                result, index_next_token, next_r, message = parse_Expr(next_token, index_next_token,0)
                                if result:
                                    return True, index_next_token, next_rules, "ok"
                                else:
                                    return False, index_next_token, -1, "error"
                        else:
                            return False, index_next_token, -1, "error"

                    else:
                        return False, index_next_token, -1, "error"




def parse_WhileLoop(next_token, index_next_token, next_rules):
    # a = ["while","(" ,parse_Condition(next_token), "{", parse_StmtList(next_token), "}"]
    while True:
        match next_rules:
            case 0:
                if next_token[index_next_token] == "while":
                        index_next_token += 1
                        if next_token[index_next_token] == "(":
                                index_next_token += 1
                                result, index_next_token, next_r, message = parse_Condition(next_token, index_next_token, 0)
                                if result:
                                        if next_token[index_next_token] == ")":
                                                index_next_token += 1
                                                if next_token[index_next_token] == "{":
                                                                index_next_token += 1
                                                                result, index_next_token, next_r, message = parse_StmtList(next_token, index_next_token, 0)
                                                                if result:
                                                                        if next_token[index_next_token] == "}":
                                                                            index_next_token += 1
                                                                            return True, index_next_token, next_rules, "ok"
                                                                        else:
                                                                            return False, index_next_token, -1, "error"
                                                                else:
                                                                    return False, index_next_token, -1, "error"
                                                else:
                                                    return False, index_next_token, -1, "error"
                                        else:
                                            return False, index_next_token, -1, "error"
                                else:
                                    return False, index_next_token, -1, "error"
                        else:
                            return False, index_next_token, -1, "error"
                else:
                    return False, index_next_token, -1, "error"


def parse_Stmt(next_token, index_next_token, next_rules):
    # a = [parse_Assignment(next_token)]
    # b = [parse_WhileLoop(next_token)]
    # c = ["break", ";"]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, message = parse_Assignment(next_token, index_next_token, 0)
                if result:
                    return result, index_next_token, next_r, message
                else:
                    next_rules+=1
            case 1:
                 result, index_next_token, next_r, message = parse_WhileLoop(next_token, index_next_token, 0)
                 if result:
                    return result, index_next_token, next_r, message
                 else:
                    next_rules += 1
            case 2:
                if next_token[index_next_token]=='break' :
                    index_next_token+=1
                    if next_token[index_next_token]=='";"':
                        index_next_token += 1
                        return True, index_next_token, next_rules, "ok"

                    else:
                        return False, index_next_token, -1, "error"
                else:
                    return False, index_next_token, -1, "error"


def parse_StmtList(next_token, index_next_token, next_rules):
     # a = [parse_Stmt(next_token),parse_StmtList(next_token)]
     # b = [""]
     while True:
         match next_rules:
             case 0:
                 result, index_next_token, next_r, message  = parse_Stmt(next_token, index_next_token, 0)
                 # VERIFICATION OF THE END
                 if index_next_token >= len(next_token):
                     if result :
                         return True, index_next_token, next_r, message
                     else :
                         return False, index_next_token, next_r, message
                 if result:
                     result, index_next_token, next_r, message =  parse_StmtList(next_token, index_next_token, 0)
                     if result:
                         return  result, index_next_token, next_r, message
                     else:
                         return "False", index_next_token, next_r, message
                 else:
                     next_rules+=1
             case 1:
                     return True, index_next_token, next_rules, "ok"




srcFile=sys.argv[1];
with tokenize._builtin_open(srcFile, 'rb') as f:
    tokList=list(tokenize.tokenize(f.readline))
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
    result, index_next_token, next_r, message  = parse_StmtList(list_token, 0, 0)
    print(result, message)
    index = 0
    verify = True




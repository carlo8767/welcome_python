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


def parse_AlphaNum(next_token):
    # Any
    a = [next_token.isalnum()]
    pass





def parse_Identifier(next_token):
    a =  ["_", parse_AlphaNum (next_token)]
    pass


def parse_Sign(next_tokenù):
    a = ["+"]
    b = ["-"]
    pass


def parse_Digits(next_token):
    pass


def parse_Number(next_token):
    a = [parse_Sign(next_token). parse_Digits(next_token)]
    c = [parse_Digits(next_token)]
    pass


def parse_Factor(next_token):
    a = [parse_Identifier(next_token)]
    b = [parse_Number(next_token)]
    c = ["(", parse_Expr(next_token),")"]
    pass


def parse_TermTail(next_token):
    a = ["*", parse_Factor(next_token),parse_TermTail(next_token)]
    d = ["/",parse_Factor(next_token),parse_TermTail(next_token)]
    g = [""]
    pass


def parse_Term(next_token):
    a = [parse_Factor(next_token),parse_TermTail(next_token)]
    pass


def parse_ExprTail(next_token):
    a = ["+", parse_Term(next_token),parse_ExprTail(next_token)]
    d = ["-" ,parse_Term(next_token),parse_ExprTail(next_token)]
    g = ["+",parse_Expr]
    i = [""]
    pass


def parse_Expr(next_token, index_next_token, next_rules):
    a = [parse_Term(next_token),parse_ExprTail (next_token)]


def parse_Assignment(next_token, index_next_token, next_rules):
    a = [parse_Identifier(next_token),"=",parse_Expr(next_token),";"]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, messag = parse_Identifier(next_token, index_next_token, next_rules)
                if result:
                    index_next_token+=1
                    if next_token[index_next_token]== "=":
                        index_next_token += 1
                        result, index_next_token, next_r, messag = parse_Expr(next_token, index_next_token, next_rules)
                        if result:
                            index_next_token += 1
                            if next_token[index_next_token] == ";":
                                return True, index_next_token, next_rules, "ok"
                            else:
                                return False, index_next_token, -1, "error"
                        else:
                            return False, index_next_token, -1, "error"
                else:
                    return False, index_next_token, -1, "error"




def parse_RelOp(next_token):
    a = ["=="]
    b = ["!="]
    c = ["<"]
    d = ["<="]

def parse_Condition(next_token):
    a = [parse_Expr(next_token),parse_RelOp(next_token), parse_Expr(next_token)]
    pass


def parse_WhileLoop(next_token):
    a = ["while","(" ,parse_Condition(next_token), "{", parse_StmtList(next_token), "}"]
    pass


def parse_Stmt(next_token, index_next_token, next_rules):
    a = [parse_Assignment(next_token)]
    b = [parse_WhileLoop(next_token)]
    c = ["break", ";"]
    while True:
        match next_rules:
            case 0:
                result, index_next_token, next_r, messag = parse_Assignment(next_token, index_next_token, next_rules)
                if result:
                    return result, index_next_token, next_r, messag
                else:
                    next_rules+=1
            case 1:
                 result, index_next_token, next_r, messag = parse_WhileLoop(next_token, index_next_token, next_rules)
                 if result:
                    return result, index_next_token, next_r, messag
                 else:
                    next_rules += 1
            case 2:
                if next_token[index_next_token]=='break' :
                    index_next_token+=1
                    if next_token[index_next_token]=='";"':
                        return True, index_next_token, next_rules, "ok"
                    else:
                        return False, index_next_token, -1, "error"
                else:
                    return False, index_next_token, -1, "error"










def parse_StmtList(next_token, index_next_token, next_rules):
     a = [parse_Stmt(next_token),parse_StmtList(next_token)]
     b = [""]
     while True:
         match next_rules:
             case 0:
                 result, index_next_token, next_r, messag  = parse_Stmt(next_token, index_next_token, 0)
                 if result:
                     index_next_token+=1
                     result, index_next_token, next_r, messag =  parse_StmtList(next_token)
                     if result:
                         return  result, index_next_token, next_r, messag
                     else:
                         return "False", index_next_token, next_r, messag
                 else:
                     next_rules+=1

             case 1:
                 if next_token[index_next_token] == "":
                     return True, index_next_token, next_rules, "ok"
                 else:
                     return False, index_next_token, -1, "error"






def parse_play(next_token, index_next_token, next_rules):
    # THIS IS ALREADY SEPARATE
    # 1 CHECK IF THE CURRENT TOKEN IS EQUALS TO THE TOKEN RULES INSIDE THE RULE ?
    # 2 YES -> THE TOKEN RULES IS EMPTY ? YES CHECK THE NEXT TOKEN NO COME BACK TO 1

    internal = {0:["3","+", lambda: parse_play(next_token)], 1:["4", lambda:parse_play(next_token)],
                2:[lambda:parse_alpha] ,3:["+", "pippo"]}
    builder_string =  [item for item in next_token]
    next_rules = next_rules
    while True:
            match next_rules:
                case 0:
                        if builder_string[index_next_token] == "3":
                            index_next_token+=1
                            if builder_string[index_next_token]  == "+":
                                index_next_token+=1
                                parse_play(next_token, index_next_token, 0)
                            else:
                                next_rules = 1
                        else:
                            next_rules = 1
                case 1:
                        if builder_string[index_next_token] == "4":
                            index_next_token += 1
                            # RESET RULES
                            parse_play(next_token, index_next_token, 0)
                        else:
                            next_rules = 2
                case 2:
                            if builder_string[index_next_token][0] == "_":
                                st = builder_string[index_next_token][1:]
                                res, next_tok, nextr, m  = parse_alpha(st, index_next_token, 0)
                                if res:
                                    return True, next_tok, nextr, m

                            else:
                                return False, index_next_token, -1, "error"

                case 3:
                          if  builder_string[index_next_token] == "+":
                               index_next_token += 1
                               if builder_string[index_next_token] == "pippo":
                                   return True, index_next_token, -1, "ok"
                               else:
                                   message = f"{builder_string[index_next_token]} is wrong. Any valid rules does not match pippo"
                                   return False, index_next_token, -1, "error"
                          else:
                              message = f"{builder_string[index_next_token]} is wrong. Any valid rules does not match +."
                              return False, index_next_token, -1, "error"


def parse_alpha(next_token, index_next_token, next_rules):
    # THIS IS ALREADY SEPARATE
    # 1 CHECK IF THE CURRENT TOKEN IS EQUALS TO THE TOKEN RULES INSIDE THE RULE ?
    # 2 YES -> THE TOKEN RULES IS EMPTY ? YES CHECK THE NEXT TOKEN NO COME BACK TO 1
    while True:
            match next_rules:
                case 0:
                        if next_token.isalnum():
                            index_next_token+=1
                            return True, index_next_token, 0, "ok"

                        else:
                            return False, index_next_token, -1, "error"







# 0,0-0,0:            ENCODING       'utf-8'
# 1,0-1,3:            NAME           'def'
# 1,4-1,13:           NAME           'say_hello'
# 1,13-1,14:          OP             '('
# 1,14-1,15:          OP             ')'
# 1,15-1,16:          OP             ':'
# 1,16-1,17:          NEWLINE        '\n'
# 2,0-2,4:            INDENT         '    '
# 2,4-2,9:            NAME           'print'
# 2,9-2,10:           OP             '('
# 2,10-2,25:          STRING         '"Hello, World!"'
# 2,25-2,26:          OP             ')'
# 2,26-2,27:          NEWLINE        '\n'
# 3,0-3,1:            NL             '\n'
# 4,0-4,0:            DEDENT         ''
# 4,0-4,9:            NAME           'say_hello'
# 4,9-4,10:           OP             '('
# 4,10-4,11:          OP             ')'
# 4,11-4,12:          NEWLINE        '\n'
# 5,0-5,0:            ENDMARKER      ''
# SPACE DOES NOT SEPARATE THE TOKNE
# https://docs.python.org/3/library/tokenize.html
# def filter_token(tokList):
#     list_token = list()
#     strig_value = ""
#     try:
#         for p in tokList:
#            if p.type not in (tokenize.ENCODING,tokenize.ENDMARKER,tokenize.NEWLINE,tokenize.NL,tokenize.INDENT,tokenize.DEDENT):
#                strig_value+= p.string
#                line = p.line
#                start , end = p.start, p.end
#                limit = end[1]
#                if line[limit] == " " or line[limit] =='\n':
#                    list_token.append(strig_value)
#                    strig_value= ""
#                elif len(line) <= limit:
#                    list_token.append(strig_value)
#                    strig_value = ""
#         print(list_token)
#
#     except Exception:
#         print("Error")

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
    index = 0
    verify = True




import sys, tokenize, io; # do not edit this line or add imports;
from tokenize import TokenInfo

from sympy import false
from uaclient.api.u.apt_news.current_news.v1 import current_news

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



"""
A -> 3+ | 4
The input 3+4 it will be reject 
coz 3+ is ending and it cannot take the next 
but if 
A -> 3+A | 4
accepted 
Lamdda anonymous function
RULES PARSES : THE TERMINAL INSIDE THE RULES IF IN A -> "a" "b" input "a" "b" valid input "ab" not valid
THE RULES MAST BE PASSED IN ORDER !!
"""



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


# result, message = play(["+pipq"], 0,0)
# MUST OK
#result, message = play(["+", "pippo"], 0,0)
# list_token = ["_count" ,"+"]
# list_token = [ "+", "pippo", "_count"]
list_token = ["3" ,"+" ,"3", "+", "_count"]
current_function = 0
index_next_token = 0
while index_next_token <= len(list_token):
    res, index_n, nr, mes =  parse_play(list_token, index_next_token, 0)
    index_next_token +=index_n
    if nr !=-1   and res and index_next_token == len(list_token):
        print(f'input is  valid')
        break
    elif res and index_next_token < (len(list_token)) :
        print(f'input is not  valid')
        break
    elif res and nr == -1 :
        print("this isis not  valid")
        continue
    else:
        print(mes)
        break








    # MUST REFUSED
    # result, message = parse_play(["+pipOo"], 0, 0)
    # result, message = play(["4","4", "+pippo"], 0,0)

#
# def parse_AlphaNum(next_token):
#     a = [next_token.isalnum()]
#     return a
#     pass
#
# def parse_Identifier(next_token):
#     a = ["_", parse_AlphaNum(next_token)]
#     pass
#
# def parse_Sign(next_token):
#     a = ["+"]
#     b = ["-"]
#     pass
#
# def parse_Digits(next_token):
#     pass
#
#
# def parse_Number(next_token):
#     a = [parse_Sign(next_token). parse_Digits(next_token)]
#     c = [parse_Digits(next_token)]
#     pass
#
#
# def parse_Factor(next_token):
#     a = [parse_Identifier(next_token)]
#     b = [parse_Number(next_token)]
#     c = ["(", parse_Expr(next_token),")"]
#     pass
#
#
# def parse_TermTail(next_token):
#     a = ["*", parse_Factor(next_token),parse_TermTail(next_token)]
#     d = ["/",parse_Factor(next_token),parse_TermTail(next_token)]
#     g = [""]
#     pass
#
#
# def parse_Term(next_token):
#     a = [parse_Factor(next_token),parse_TermTail(next_token)]
#     pass
#
#
# def parse_ExprTail(next_token):
#     a = ["+", parse_Term(next_token),parse_ExprTail(next_token)]
#     d = ["-" ,parse_Term(next_token),parse_ExprTail(next_token)]
#     g = ["+",parse_Expr]
#     i = [""]
#     pass
#
#
# def parse_Expr(next_token):
#     a = [parse_Term(next_token),parse_ExprTail (next_token)]
#
#
# def parse_Assignment(next_token):
#     a = [parse_Identifier(next_token),"=",parse_Expr(next_token),";"]
#     pass
#
#
# def parse_RelOp(next_token):
#     a = ["=="]
#     b = ["!="]
#     c = ["<"]
#     d = ["<="]
#
# def parse_Condition(next_token):
#     a = [parse_Expr(next_token),parse_RelOp(next_token), parse_Expr(next_token)]
#     pass
#
#
# def parse_WhileLoop(next_token):
#     a = ["while","(" ,parse_Condition(next_token), "{", parse_StmtList(next_token), "}"]
#     pass
#
#
# def parse_Stmt(next_token):
#     a = [parse_Assignment(next_token)]
#     b = [parse_WhileLoop(next_token)]
#     c = ["break", ";"]
#     pass
#
#
# def parse_StmtList(next_token):
#      a = [parse_Stmt(next_token),parse_StmtList(next_token)]
#      b = [""]
#
#
#
#
#
#
#
#
#
# srcFile=sys.argv[1];
# with tokenize._builtin_open(srcFile, 'rb') as f:
#     tokList=list(tokenize.tokenize(f.readline))
#     list_token = [item.string
#         for item in tokList
#         if item.type not in (
#             tokenize.ENCODING,
#             tokenize.ENDMARKER,
#             tokenize.NEWLINE,
#             tokenize.NL,
#             tokenize.INDENT,
#             tokenize.DEDENT)
#     ]
#     print(list_token)
#     index = 0
#     verify = True
#     # while verify:
#     #     current_token = list_token[index]
#     #     match current_token:
#     #         case :
#



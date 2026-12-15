file_name = "short.txt"

import ply.lex as lex

def get_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        lines = [line.rstrip() for line in f]
    return lines

keywords = (
    'AT', 'BETWEEN', 'IS', 'FROM', 'AND'
)

tokens = keywords + (
    'ID', 'LOCATION', 'DISTANCE'
)

def t_ID(t):
    r'[A-Z]+'
    if t.value in keywords:
        t.type = t.value
    return t

def t_LOCATION(t):
    r'\d+,\d+'
    l = t.value.split(',')
    t.value =(int(l[0]), int(l[1]))
    return t

def t_DISTANCE(t):
    r'[+-]\d+,[+-]\d+'
    l = t.value.split(',')
    t.value =(int(l[0]), int(l[1]))
    return t

# Define a rule so we can track line numbers
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)    

t_AT = r'at'
t_BETWEEN = r'between'
t_IS = r'is'
t_AND = r'and'
t_FROM = r'from'
t_ignore = ' \t'

# Build the lexer
lexer = lex.lex()



input = 'C is -91,+60 from D'
lexer.input(input)
for tok in lexer:
    print(tok)

def day1():
    pass


def day2():
    pass



# if __name__ == "__main__":
#     day1()
#     day2()
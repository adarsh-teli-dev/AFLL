# lexer.py
# SQL Lexical Analyzer for PLY
# Supports: SELECT, CREATE TABLE, INSERT, UPDATE, DELETE

import ply.lex as lex

# Reserved keywords in SQL
reserved = {
    'select': 'SELECT',
    'from': 'FROM',
    'where': 'WHERE',
    'insert': 'INSERT',
    'into': 'INTO',
    'values': 'VALUES',
    'create': 'CREATE',
    'table': 'TABLE',
    'update': 'UPDATE',
    'set': 'SET',
    'delete': 'DELETE',
    'int': 'INT',
    'varchar': 'VARCHAR',
    'float': 'FLOAT',
    'char': 'CHAR',
    'date': 'DATE',
    'and': 'AND',
    'or': 'OR',
    'not': 'NOT',
    'null': 'NULL',
    'primary': 'PRIMARY',
    'key': 'KEY',
}

# List of token names
tokens = [
    'ID',
    'NUMBER',
    'STRING',
    'COMMA',
    'SEMICOLON',
    'LPAREN',
    'RPAREN',
    'EQUALS',
    'STAR',
    'LT',
    'GT',
    'LE',
    'GE',
    'NE',
    'PLUS',
    'MINUS',
    'DIVIDE',
] + list(reserved.values())

# Regular expression rules for simple tokens
t_COMMA = r','
t_SEMICOLON = r';'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_EQUALS = r'='
t_STAR = r'\*'
t_LT = r'<'
t_GT = r'>'
t_LE = r'<='
t_GE = r'>='
t_NE = r'!=|<>'
t_PLUS = r'\+'
t_MINUS = r'-'
t_DIVIDE = r'/'

# Rule for identifiers and reserved keywords
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value.lower(), 'ID')
    return t

# Rule for numbers (integers and floats)
def t_NUMBER(t):
    r'\d+(\.\d+)?'
    if '.' in t.value:
        t.value = float(t.value)
    else:
        t.value = int(t.value)
    return t

# Rule for string literals
def t_STRING(t):
    r"'[^']*'"
    t.value = t.value[1:-1]  # Remove quotes
    return t

# Rule for single-line comments
def t_COMMENT(t):
    r'--.*'
    pass  # Ignore comments

# Rule for newlines
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Ignored characters (spaces and tabs)
t_ignore = ' \t'

# Error handling rule
def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

# Build the lexer - THIS IS IMPORTANT!
lexer = lex.lex()

# Test function (optional, for debugging)
if __name__ == "__main__":
    data = "SELECT * FROM users WHERE age > 18;"
    lexer.input(data)
    for tok in lexer:
        print(tok)
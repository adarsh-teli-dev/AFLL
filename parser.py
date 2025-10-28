# parser.py
# SQL Parser for PLY
# Implements grammar rules for: SELECT, CREATE TABLE, INSERT, UPDATE, DELETE

import ply.yacc as yacc
from lexer import tokens

# Starting rule
def p_sql_statement(p):
    '''sql_statement : statement SEMICOLON
                     | statement'''
    print("Valid SQL Statement!")

# Main statement types
def p_statement(p):
    '''statement : select_statement
                 | create_table_statement
                 | insert_statement
                 | update_statement
                 | delete_statement'''
    pass

# ==================== SELECT STATEMENT ====================
# SELECT column_list FROM table [WHERE condition]
def p_select_statement(p):
    '''select_statement : SELECT column_list FROM ID
                        | SELECT column_list FROM ID WHERE condition'''
    pass

def p_column_list(p):
    '''column_list : STAR
                   | column_names'''
    pass

def p_column_names(p):
    '''column_names : ID
                    | ID COMMA column_names'''
    pass

# ==================== CREATE TABLE STATEMENT ====================
# CREATE TABLE table_name (column_definitions)
def p_create_table_statement(p):
    '''create_table_statement : CREATE TABLE ID LPAREN column_definitions RPAREN'''
    pass

def p_column_definitions(p):
    '''column_definitions : column_definition
                          | column_definition COMMA column_definitions'''
    pass

def p_column_definition(p):
    '''column_definition : ID datatype
                         | ID datatype PRIMARY KEY'''
    pass

def p_datatype(p):
    '''datatype : INT
                | FLOAT
                | CHAR LPAREN NUMBER RPAREN
                | VARCHAR LPAREN NUMBER RPAREN
                | DATE'''
    pass

# ==================== INSERT STATEMENT ====================
# INSERT INTO table_name VALUES (value_list)
# INSERT INTO table_name (column_list) VALUES (value_list)
def p_insert_statement(p):
    '''insert_statement : INSERT INTO ID VALUES LPAREN value_list RPAREN
                        | INSERT INTO ID LPAREN column_names RPAREN VALUES LPAREN value_list RPAREN'''
    pass

def p_value_list(p):
    '''value_list : value
                  | value COMMA value_list'''
    pass

def p_value(p):
    '''value : NUMBER
             | STRING
             | NULL'''
    pass

# ==================== UPDATE STATEMENT ====================
# UPDATE table_name SET assignments WHERE condition
def p_update_statement(p):
    '''update_statement : UPDATE ID SET assignment_list
                        | UPDATE ID SET assignment_list WHERE condition'''
    pass

def p_assignment_list(p):
    '''assignment_list : assignment
                       | assignment COMMA assignment_list'''
    pass

def p_assignment(p):
    '''assignment : ID EQUALS value
                  | ID EQUALS expression'''
    pass

# ==================== DELETE STATEMENT ====================
# DELETE FROM table_name WHERE condition
def p_delete_statement(p):
    '''delete_statement : DELETE FROM ID
                        | DELETE FROM ID WHERE condition'''
    pass

# ==================== CONDITION (WHERE CLAUSE) ====================
def p_condition(p):
    '''condition : comparison
                 | condition AND condition
                 | condition OR condition
                 | NOT condition
                 | LPAREN condition RPAREN'''
    pass

def p_comparison(p):
    '''comparison : ID EQUALS value
                  | ID NE value
                  | ID LT value
                  | ID GT value
                  | ID LE value
                  | ID GE value
                  | ID EQUALS ID
                  | ID NE ID
                  | ID LT ID
                  | ID GT ID
                  | ID LE ID
                  | ID GE ID'''
    pass

# ==================== EXPRESSIONS ====================
def p_expression(p):
    '''expression : expression PLUS term
                  | expression MINUS term
                  | term'''
    pass

def p_term(p):
    '''term : term STAR factor
            | term DIVIDE factor
            | factor'''
    pass

def p_factor(p):
    '''factor : NUMBER
              | ID
              | LPAREN expression RPAREN'''
    pass

# Error rule for syntax errors
def p_error(p):
    if p:
        print(f"Syntax error at token '{p.value}'")
        raise SyntaxError(f"Invalid SQL syntax at '{p.value}'")
    else:
        print("Syntax error: Unexpected end of input")
        raise SyntaxError("Invalid SQL syntax")

# Build the parser
parser = yacc.yacc()
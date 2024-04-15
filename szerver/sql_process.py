import sqlparse

class attribute:
    def __init__(self):
        name=""
        type=""
        length=1
        is_primary_key=0
        is_foreign_key=0
        is_unique_key=0
    #def __init__(self, name, type, length, is_primary_key, is_foreign_key, is_unique_key)

def process_command(command):
    parsed_sql = sqlparse.parse(command)
    parsed_statement = parsed_sql[0]
    print(parsed_statement)

    table_name = None
    attribute_names = []
    for token in parsed_statement.tokens:
        if token.ttype is sqlparse.tokens.DDL:
            table_name = token._get_repr_name()
        elif isinstance(token, sqlparse.sql.IdentifierList):
            for identifier in token.get_identifiers():
                attribute_names.append(identifier.get_name())
    print(f'Table {table_name} has the following attributes: {attribute_names}')

command ="""
CREATE TABLE Employee(
    EmployeeID INT PRIMARY KEY,
    Name CHAR(30),
    Salary FLOAT,
    CompanyID INT FOREIGN KEY REFERENCES Company(CompanyID)
)
"""

process_command(command)

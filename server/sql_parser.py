import re

commands = ['create', 'drop']
types = ['char', 'int', 'float', 'bit']

def parse_command(full_command):
    full_command = full_command.lower()
    command = full_command.split(' ')[0]

    full_command = re.sub(' +', ' ', full_command)
    full_command = full_command.replace(' ,', ',')

    print(full_command)
    if command not in commands:
        return(0, 'Incorrect command')
    else:
        return(1, 'Correct commands')

command = 'CREATE TABLE Markak(\nMarkaID INT ,\nNev CHAR(25),\nNepszerusegi_index INT\n);'
print(parse_command(command))
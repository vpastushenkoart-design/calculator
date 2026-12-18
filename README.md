#Calculator
A Python 3 calculator used from the Terminal, step by step in SCC4910.
The calculator can be used through the terminal.

#What will do
- Add, subtract, multiply and divide two numbers; display the result.
- Read calculations from a CVS file
- Save calculation result into separate CVS file

#Acceptance criteria
- All four operations return correct results
- Invalid operations will return "UNKNOWN_OPERATION'
- Invalid numbers will return "INVALID_NUMBER"
- dividing by zero will return "DIVISION_BY_ZERO"
- Supports negative and decimal numbers 

#Software requirements & versions
- Python 3.14.4 for local enviroment 
- Docker 29.1.3
- Git 
- pytest 

#How to install & run

#Testing
The project uses pytest to test the calculator functions
To activate uni Python enviroment:
source /opt/python-venv/sccm-4910/bin/activate

for independent local enviroment install the extensions from:
requirements-dev.txt

#Batch commands

#Hook setup

#Docker instructions

#CI

#Rlease notes

#Reused materials & AI declaration

#to run local quality gate
./check.sh
Expected result: five passing tests and message 'passed'
Echo $? exit status 0 means that all tests passed. Non zero exit status means failure

#Calculator

A Python 3 calculator used from the Terminal, step by step in SCC4910.

##What will do
Add, subtract, multiply and divide two numbers; display the result.

#How to run it  
RUn following command from project directory:
./run.sh
From Week 3: python3 calculator.py
Enter the first number, operator (+ - * /), then second  number. 
The program prints Result: followed by the answer.

 #Automated testing
The project uses pytest to test the calculator functions
To activate uni Python enviroment:
source /opt/python-venv/sccm-4910/bin/activate

for independent local enviroment install the extensions from:
requirements-dev.txt

#to run local quality gate
./check.sh
Expected result: five passing tests and message 'passed'
Echo $? exit status 0 means that all tests passed. Non zero exit status means failure

At the beginning of the coursework I already had a calculator which was created during 
the previous labs. I decided to keep the original calculator functions because there 
was no need to implement the same functions again. These functions were reused in 
batch_calculator.py for processing calculations from CSV files.
During the implementation I also needed to validate the input. For example, remove 
unnecessary whitespaces, convert operands into float numbers and return errors for 
invalid calculations. The program also needed to check errors in a specific order. 
Additional tests were created to check these situations. At the end there were 19 tests, 
including 6 tests from the original calculator.
One of the first problems occurred while testing the addition operation. Numbers 5 and 
4 were selected for the test and the expected result was 9 with no errors. But the 
expected tuple was not returned because process_calculation() was not implemented yet. 
Before the fix 6 tests passed and one failed with NotImplementedError. The outcome was 
saved in evidence/before.txt. After implementing the function, all 7 tests passed.
Initially I did not really understand the purpose of the pre-commit hook because they 
were already executing pytest locally. After adding tests for the remaining operations 
I attempted to commit the changes. Due to the non-zero exit status returned by check.sh 
so Git blocked the commit. After implementing the remaining operations, all 11 tests 
passed and the commit was allowed. Both attempts were saved in evidence/hook_blocked.txt 
and evidence/hook_allowed.txt.
The normal and mixed batches were executed in both environments. Even with four calculation 
errors in the mixed batch, the program continued processing the remaining calculations. 
The exit status was 0 because the batch itself was successfully processed. After comparing 
the native and docker output files using diff, no differences were found.
There were also some problems during smoke testing. The expected output contained 20 instead 
of 20.0. Although the calculation result was correct, the files were different and diff 
returned a non-zero exit status. After correcting the expected output format, the smoke test 
passed.
If I were doing this coursework again, I would save and organise evidence during each stage 
of development. Also sometimes it was difficult to understand some concepts fully so I spent 
a lot of time to google or sort out those concepts independently from coursework.
Before this coursework I mainly concentrated on implementing the functionality of a program.
During development I understood more about automated testing, Git, CI and how the 
application can be executed in different environments.

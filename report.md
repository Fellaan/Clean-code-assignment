# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Felix Rosander Lilja*
- **Email:** *Felix-lilja@hotmail.com*
- **Education program:** *Datasystem utvecklings programmet*
- **Group in Assignment 2:** *Group 5 link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1
I think that clean code is code that is maintanable and readable. Anyone that understands the language should be able to open the code and get a grasp of what it does quite quickly. Variables, methods and class names are clear and should be descriptive of their purpose.
<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

- Wrote some tests and started to understand how tests in python is written, how you create an object for testing purposes in python, how to create mock data to check the random parts, asserts and pytest.raises.

- 100% coverage tells me that "all of the code is under test", but bugs can still be found as the coverage only tells me that each line of code is under test. Lower coverage will tell me that I probably should have more tests but. Even though i have 100% coverage bugs can still exist thus edge-cases may still need tests. 

- The bug that was in the code needed a test that checks for the exact goal, not above it. Both tests should exist as both the exact and above goal needs to be tested.

- Some other tests that could be done, check that game is reset after winning (that scores dont carry over), when a player 1 holds does player 2 score stay the same? Check for a negative goal value when game is created.



### What I did

- Although i forgot to commit each time for this part of the assingment, i feel like this was a good thing cause now i most definetly wont forget it more times. The commit that I did after i was done with most of the tests. [7a1f6](https://github.com/Fellaan/Clean-code-assignment/commit/7a1f6a8945837d5cbe5bff5564701e8a560118c0)

### An open question

- What does 100% coverage actually tell us? 

- Which code is *worth* testing?

### What I think now

- Unit tests are a good way to understand the scope of the code and what the code should do. The characterisation tests that we wrote here tell us what we expect from the code before we do any refactoring. Making sure that we can refactor the code without changing the underlying behaviour/rules that the original code had.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

- Trouble figuring out how I would move the FakeDie Class and method to make it work. Got it working after changing each call to the new method defined in the conftest.py

- 3, did not find any need to refactor. No duplicate names and things are quite clear. Class name could be changed from HoldAt maybe since its more of  a method rather than a class name.

- Interesting to force oneself to write a test and then force it to fail to check that it will fail. We didnt do this in the OOD course, there we added tests after most of the code was written. Didnt do true TDD

- Add some commits from this part.

- Refactoring tests with parametrize, lets us test several things with one test and different parameters [13e66db](https://github.com/Fellaan/Clean-code-assignment/commit/13e66db96a9203642660c16dbb2ac27ca110b75f)


- Refactoring, forgot to remove a test [a41abda](https://github.com/Fellaan/Clean-code-assignment/commit/a41abda6da89fe9931a23b2e8095e5ada7ae85de)


- Refactoring, splitting logic into functions [502438](https://github.com/Fellaan/Clean-code-assignment/commit/502438bfff0bed0c9a03d96b8b2c22dbf75ad498)

### What I did

- I definetly did it wrong in the beginning as i did not mark every red test as an Xfail, but I got the hang of it later in the assignment, so there are atleast some that are marked. But some are just committed with the comment Red: and then what i did.

- Wrote tests for the strategy, what it should return. Each test was first red and then I implemented the least amount of code to get that test green.

### An open question

- Is this actually used as a way of developing code today?

- Could this way of coding be combined with other strategies to make it more efficient?

### What I think now

- A bit tedious to code this way, especially if following the exact way we did in this part. By writing a test, marking it as an expected fail, committing and then write the least amount of code to make it pass. Personally i would probably write some tests and then try to make each of them pass, commiting each green test instead of each red and green.

- You get to focus on only one part, as the test that you write force you to implement one specific behaviour. So the code is quite efficient and does only what it is supposed to do. Though the code goes through many iterations of what it looks like before it gets its final form. It takes some time to get to a finished product.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

- Inputs are hard to test, especially when hard implemented. Creating a seam might not be the most obvious way to solve it when youve never done it before, but it is a good solution that forces oneself to think more about how the code is written from the beginning to make it more testable and reliable in that sense.

- Prints have the same problem as input, we cant really test it without a seam as theyre just printed in the bash terminal. So same thing here, creating the seam feels mandatory to be able to test it. Unless the text is a return from a function, but then we still cant test the print.

- The dice was not tested, as it is hard to test for randomness. This could be a part that would have to be tested during runtime. Making sure that it works as intended when the program is running.

- Doing test doubles with parametrize is really nice, since we can create several inputs for "one" test case. Sush as checking that any answer but h will roll the die. By using parametrize I could skip alot of duplicate tests and just "reuse" one test for it if I expect the same outcome.

- I personally feel like writing the tests with the help monkeypatch is a good way to do the tests and to create the inputs that each test requires. Although i somewhat feel like I havent really done anything with it, since we get it as a finished function. And understanding exactly what it does in the code is somewhat tricky, though when it is setup it is really easy and straightforward to use. 

### What I did

- Dependency injection for the dice in human and computer turn, this allows for easier testing changing the code during the tests. Also allows the tests for computer turn to run faster as i can pass in a time to change the variable that the computer sleeps. Putting this to 0 runs the tests faster as it doesnt have to wait for each roll. [c6fcc5](https://github.com/Fellaan/Clean-code-assignment/commit/c6fcc570505a8e5dab12dadff635757bc266a001)

- Moving logic from the decisions in the human turn to its own function. Making it possible to test the is_hold function on its own instead of having to test it through the human turn function. Also some of the tests are written with parametrize to reduce the amount of tests written, allowing me to test the function with different inputs that have the same outcome. [445e24](https://github.com/Fellaan/Clean-code-assignment/commit/445e24232b3401d54fd38f353beeb7c546598735)

### An open question

- What other tools exist for this?

- Is all "good" code written with this in mind?

### What I think now

- I enjoyed this part, as this way of thinking is somewhat new for me. Sure we have written tests in another course before but there we did not have to write any tests for the "user interface" so no prints or inputs was tested. So we only tested the functions in the "domain layer" where most of logic was found. But with these tests we put each small function under tests and then also the bigger picture of the larger functions are tested aswell. 

- We also havent really refactored any code. So this was also fun, going through the steps of writing the characterization tests to find out what the code actually should do and then finding ways to break parts out to make new functions that make the code easier to read and to work with. This feels like a skill that could be really important, especially with the amount of ai written code that sometimes has some hallucination and some dead code that is not needed. Or just bad human code. Finding this and making the code more efficient seems like something that we will have to do when we actually work at a company. 


## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

- I feel like the biggest difference that made the code easier to read was changing the mysterious names so renaming variables to something that actually made sense made the code so much easier to read. Atleast for understanding what was updated ect. Else i feel that breaking the long function was probably the biggest thing. 

- There were several things that made the code easier to read, refactoring the mysterious names made the variables easier to follow and understand their place in the code. Changing the primitive obsession in the for loop also made things way easier to read as instead of just knowing order[0] now i could actually understand what each thing was. And then the long functions, exrtracting what part of the code does what. making the function names clear to what they do instead of checking for things and just doing them in a longer function.

- The refactorings that made the least difference, in terms of readability for me was probably some magic number refactorings. Most of them were quite straight forward from the get go in my mind. But after the refactoring they do make a difference especially if we come back to the code, not having psuedo random numbers scattered around in the code will definetly help to understand it in the future.

-Im going to re-read this code in a day or two to allow myself to smell it agian to see if i can find anything that i would change. As i feel like having touched the code quite a bit you get a little bit blind. I feel like this is probably good enough though, it feels good and i wouldnt extract more functions at this moment. Since there is a point where moving things into its own function just for the sake of it can hurt the readability. Im on the edge if the discount and delivery needs their own functions as they got really small. But i think that it made the code a little bit easier to understand.

### What I did

- Most proud over these two where I split the calculation into one function and creation of the receipt into another. Since i feel like this made the most sense to do at that part, when i had both methods combined in one it did two things at once and i wanted to have them seperate. I probably should have done this big split first, as this split could have simplified some other things that happend in the code. I might not had made as many functions as i did if i had done this earlier. As some of the splt made sense before but might not after?!  [f03d54] (https://github.com/Fellaan/Clean-code-assignment/commit/f03d542a3277cba33bd2e5f158e5b1fd9fdbc67c) [309bf4](https://github.com/Fellaan/Clean-code-assignment/commit/309bf44bb43a370e94d1aa63941c76eb10abaf8a) This was two quite big changes and maybe should be smaller, cause i kinda got some problems and had to debug a little bit, but i felt that i could not have done it in smaller steps as the calculations requries all of the information and implementing the formatting of the receipt in smaller bits would have been hard? or atleast wierd with smaller steps.

- Most other refactors was kept quite small, as i only extracted small bits of the code.


### An open question

- When is refactoring unnecessary? 

- How many iterations of refactoring should a codebase go through? since each developer will impose their own taste?

- Could over refactoring cause harm to the code?

- Whats the smallest function that should be broken out?

- Is it ever okay to use primitive obsession in the code, or should we always try to unpack with names?

I think that clean code is code that is maintanable and readable. Anyone that understands the language should be able to open the code and get a grasp of what it does quite quickly. Variables, methods and class names are clear and should be descriptive of their purpose.

### What I think now

- I still quite agree with my statement from the beginning of the course. Anyone that is proficient in the language that the code is written in should be able to quite quickly get a grasp of what the code does. Bigger functions have a small comment about what it does describing not exactly what it does but what it provides to the codebase and what it returns.

- Variables are descriptive and shouldnt be vauge.
- Method names should also be descriptive, if it is a bigger method let a small comment describe its functionality.

- If possible you should get a small understanding of each step that is made in the *Main* method that creates the connections between the methods. 

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

- The thing that suprised me the most is the fact that the cyclomatic complexity of extras_price, process_order and format_reciept got the same score of 5. And then them cognitive gave them different scores, extras_price got a 6, process_order got a 4 and format reciept got 5. In my opinion extras_price is the easiest of the three to read, but the metrics do not agree with me.

- Renaming the variables gave no score but significantly approved the readability of the code.

- If a colleague told me that they refactored the code and maintainability index went up by 10, I would probably trust them that the score went up but I would also want to read the code. And my first question would probably be did you add a bunch of comments?

- Goodharts law, when a measurement becomes a target it ceases to be a good measurement. Metrics should be a tool to help write more sustainable code, not a target that should be fulfilled.

### What I did



### An open question

- Do companies hold a "standard" score that the code should be?

### What I think now
- Metrics can be a good way to catch code that should be refactored, but you should not blindly trust them. Several things can slip through them, such as the variable names. So reading the actual code is still important.

- Maintainability index giving bonus score for comments, as writing comments that might not be needed will result in a higher score.

- Using more than one metric is good, as some improvements could improve the score on one metric but might not affect another. So using metrics that complement eachother well is a good idea.

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

BUGS IN QUIZ:

CHOSE CATEGORY:
If anything but all lowercase is written when choosing category, the game crashes. if animals is written as Animals it crashes, no input handling is done here.


Start game without a name


Answers default to A if no answer is input


Can still pick a answer that is removed by joker?


After using joker, it still says that  we can input j for the 50/50 joker



WHAT MAKES IS HARD TO TEST:

in ask, input is used -> Should be a seam, ask()

in ask, print is used -> Should be a seam, say()

in play, print is used -> Should be a seam, say()

in main(), print is used -> Should be a seam say()

in main(), input is used -> Should be a seam ask()


Should it be put in a class?


SMELLS:

Global:

mysterious name: data, right


get_hs():
mysterious name: get_hs(), hs 


save(name, s, cat, t):
mysterious name: s, cat, t, hs,

=======================================
 
ask(q, n, total):

Mixed responsibilities / long function: 
Joker could be its own function
Picking questions could be its own function

mysterious name: q, n, t0, a, wrong, t, p, x, o

Magic number: print statements 40, p = q["level] * 10,
if t < 5 (5, +5,
elif t < 10 ( 10, + 2),
streak % 3 == 0 ?

comments : both comments can be removed if things are broken down into different functions.

Possible repeated conditionals, but one elif should be fine imo.

================================================================

play()

Mixed responsibilities / long function:
New game function could be made, resetting the global states.

End screen function
high score function


mysterious names: 
for q in data? for question in data why data?
cats, qs, start(start_time), t, pct?, hs.

duplicated code:
print("=" * 40)

magic numbers: 
40, 100, pct 100, 60, 40

repeated conditional:
pct part, lookup table?


## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->

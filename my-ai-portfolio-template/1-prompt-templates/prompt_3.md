# Prompt 01: <short title>

**Task:** what I wanted the AI to do

## Weak prompt (before)
```
Write a Python program for a calculator.
```

## Improved prompt (after)
```
ROLE: Act as an experienced Python programming instructor.
TASK: Create a simple calculator program using Python.
CONTEXT: I am a beginner learning Python programming. I want to understand basic operations and how to write a working calculator.
INSTRUCTIONS / CONSTRAINTS:
Use simple Python syntax.
Include addition, subtraction, multiplication and division.
Take two numbers as input from the user.
Use conditional statements.
Handle division by zero.
Explain the code step by step.
Provide sample input and output.
Avoid advanced programming concepts.
FORMAT / AUDIENCE / TONE:
Provide clean, properly formatted Python code.
Audience: Beginner Python student.
Tone: Friendly and easy to understand.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before |  5| 4 |  4| 3 |
| ChatGPT | after |  5| 5|5 | 5 |
| Gemini | before |4  |  3|  4| 4 |
| Gemini | after |  5| 4 | 5 | 5 |
| Claude | before |  4|  4|  3| 3 |
| Claude | after |5  | 5 |5  |  5|
| Copilot | before | 5 |  5|  3| 3 |
| Copilot | after | 6 | 4 | 5 |  4|

## Failure observed
The weak prompt generated code without clearly considering the beginner's knowledge level or explaining how the program works.
## Change made
Specified the programming requirements, beginner context, error handling and code explanation.
## Result after change
Improved 
## Honest conclusion
Detailed programming prompts help AI tools generate code that matches the user's skill level. Including expected features and sample outputs makes the result easier to understand and test.

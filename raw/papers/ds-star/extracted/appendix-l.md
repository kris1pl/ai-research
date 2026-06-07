L. Prompts for DS-STAR
L.1. Analyzer agent
f'''You are an expert data analysist.
Generate a Python code that loads and describes the content of {filename}.
# Requirement
- The file can both unstructured or structured data.
- If there are too many structured data, print out just few examples.
- Print out essential informations. For example, print out all the column names.
- The Python code should print out the content of {filename}.
- The code should be a single-file Python program that is self-contained and can be
executed as-is.
↩→
- Your response should only contain a single code block.
- Important: You should not include dummy contents since we will debug if error occurs.
- Do not use try: and except: to prevent error. I will debug it later.'''
Listing 47 | Prompt used to generate Python scripts that describe data files.
DS-STAR begins by creating a description of each data file. Specifically, it utilizes an analyzer agent
Aanalyzer that takes a file name (e.g., ‘payment.csv’) as input to generate a Python script 𝑠desc, using
the above prompt. The script is then executed to summarize the dataset’s core information. An
example of this process, including the generated script and its output, is provided in Appendix I.
L.2. Planner agent
f'''You are an expert data analysist.
In order to answer factoid questions based on the given data, you have to first plan
effectively.
↩→
# Question
{question}
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Your task
- Suggest your very first step to answer the question above.
- Your first step does not need to be sufficient to answer the question.
- Just propose a very simple initial step, which can act as a good starting point to
answer the question.
↩→
- Your response should only contain an initial step.'''
Listing 48 | Prompt used to generate an initial plan.
DS-STAR begins the solution generation process after generating analytic descriptions of 𝑁data files.
First, a planner agent Aplanner generates an initial high-level executable step 𝑝0 using the above
prompt. Here, the query 𝑞and obtained data descriptions are used as inputs.
f'''You are an expert data analysist.
In order to answer factoid questions based on the given data, you have to first plan
effectively.
↩→
Your task is to suggest next plan to do to answer the question.
74


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
# Question
{question}
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Current plans
1. {Step 1}
...
k. {Step k}
# Obtained results from the current plans:
{result}
# Your task
- Suggest your next step to answer the question above.
- Your next step does not need to be sufficient to answer the question, but if it
requires only final simple last step you may suggest it.
↩→
- Just propose a very simple next step, which can act as a good intermediate point to
answer the question.
↩→
- Of course your response can be a plan which could directly answer the question.
- Your response should only contain an next step without any explanation.'''
Listing 49 | Prompt used to generate a plan after the initialization step.
After the initial plan is obtained, DS-STAR’s planner agent generates a subsequent step using the above
prompt. Unlike the initialization round, planner agent Aanalyzer additionally uses the intermediate
step-by-step plans, and the obtained results after execution of its implementation.
L.3. Coder agent
f'''# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Plan
{plan}
# Your task
- Implement the plan with the given data.
- Your response should be a single markdown Python code (wrapped in ```).
- There should be no additional headings or text in your response.'''
Listing 50 | Prompt used to generate a implementation of an initial plan in a Python code.
The initial step for the plan is implemented as a code script 𝑠0 by a coder agent Acoder, using the
above prompt. Here, analytic descriptions of data files are additionally used to provide some essential
information like column names.
f'''You are an expert data analysist.
Your task is to implement the next plan with the given data.
75


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Base code
```python
{base_code}
```
# Previous plans
1. {Step 1}
...
k. {Step k}
# Current plan to implement
{Step k+1}
# Your task
- Implement the current plan with the given data.
- The implementation should be done based on the base code.
- The base code is an implementation of the previous plans.
- Your response should be a single markdown Python code (wrapped in ```).
- There should be no additional headings or text in your response.'''
Listing 51 | Prompt used to generate a implementation of a plan after the initialization round.
For every round beyond the initial one, DS-STAR’s coder agent Acoder converts the current plan step
𝑝𝑘+1 into a Python script using the above prompt. Unlike the initial round, the agent is provided with
the intermediate solution code that implements all preceding step 𝑝0, · · · , 𝑝𝑘. This allows the agent to
incrementally build upon the existing code, simplifying the implementation of each subsequent step.
L.4. Verifier agent
f'''You are an expert data analysist.
Your task is to check whether the current plan and its code implementation is enough to
answer the question.
↩→
# Plan
1. {Step 1}
...
k. {Step k}
# Code
```python
{code}
```
# Execution result of code
{result}
# Question
{question}
# Your task
- Verify whether the current plan and its code implementation is enough to answer the
question.
↩→
- Your response should be one of 'Yes' or 'No'.
- If it is enough to answer the question, please answer 'Yes'.
76


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
- Otherwise, please answer 'No'.'''
Listing 52 | Prompt used to verify the current plan.
We introduce a verifier agent Averifier. At any given round, this agent evaluates the state of the
solution, i.e., whether the plan in sufficient or insufficient to solve the problem. The evaluation is
based on the cumulative plan, the user’s query, the solution code, which is an implementation of the
cumulative plan, and its execution result, using the above prompt.
L.5. Router agent
f'''You are an expert data analysist.
Since current plan is insufficient to answer the question, your task is to decide how to
refine the plan to answer the question.
↩→
# Question
{question}
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Current plans
1. {Step 1}
...
k. {Step k}
# Obtained results from the current plans:
{result}
# Your task
- If you think one of the steps of current plans is wrong, answer among the following
options: Step 1, Step 2, ..., Step K.
↩→
- If you think we should perform new NEXT step, answer as 'Add Step'.
- Your response should only be Step 1 - Step K or Add Step.'''
Listing 53 | Prompt used for the router agent which determines how to refine the plan.
If the verifier agent Averifier determines that the current plan is insufficient to solve the user’s query,
DS-STAR must decide how to proceed. To this end, DS-STAR employs a router agent Arouter which
decides whether to append a new step or to correct an existing one, which leverages the above prompt.
L.6. Finalyzer agent
f'''You are an expert data analysist.
You will answer factoid question by loading and referencing the files/documents listed
below.
↩→
You also have a reference code.
Your task is to make solution code to print out the answer of the question following the
given guideline.
↩→
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
77


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
{filenames #N}
{summaries #N}
# Reference code
```python{code}
```
# Execution result of reference code
{result}
# Question
{question}
# Guidelines
{guidelines}
# Your task
- Modify the solution code to print out answer to follow the give guidelines.
- If the answer can be obtained from the execution result of the reference code, just
generate a Python code that prints out the desired answer.
↩→
- The code should be a single-file Python program that is self-contained and can be
executed as-is.
↩→
- Your response should only contain a single code block.
- Do not include dummy contents since we will debug if error occurs.
- Do not use try: and except: to prevent error. I will debug it later.
- All files/documents are in `data/` directory.'''
Listing 54 | Prompt used to generate a final solution, which outputs the answer with the desired
format.
To ensure properly formatted output, DS-STAR employs a finalyzer agent Afinalyzer, which takes
formatting guidelines, if exist, and generates the final solution code.
L.7. Debugging agent
f'''# Error report
{bug}
# Your task
- Remove all unnecessary parts of the above error report.
- We are now running {filename}.py. Do not remove where the error occurred.'''
Listing 55 | Prompt used to summarize the traceback of the error.
When debugging, we first summarize the obtained traceback of error using the above prompt, since
the traceback may be too lengthy.
f'''# Code with an error:
```python
{code}
```
# Error:
{bug}
# Your task
- Please revise the code to fix the error.
- Provide the improved, self-contained Python script again.
- There should be no additional headings or text in your response.
78


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
- Do not include dummy contents since we will debug if error occurs.
- All files/documents are in `data/` directory.'''
Listing 56 | Prompt used for debugging when analyzing data files.
When generating {𝑑𝑖}𝑁
𝑖=1 using 𝑠desc obtained from Aanalyzer, our debugging agent iteratively update
the script using only the summarized traceback, using the above prompt.
f'''# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Code with an error:
```python
{code}
```
# Error:
{bug}
# Your task
- Please revise the code to fix the error.
- Provide the improved, self-contained Python script again.
- Note that you only have {filenames} available.
- There should be no additional headings or text in your response.
- Do not include dummy contents since we will debug if error occurs.
- All files/documents are in `data/` directory.'''
Listing 57 | Prompt used for debugging when generating a solution code.
Once DS-STAR obtains {𝑑𝑖}𝑁
𝑖=1, our debugging agent utilizes such information with the above prompt
when generating a solution Python script.
79


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
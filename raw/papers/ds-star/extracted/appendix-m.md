M. Prompts for DS-STAR+
M.1. Sub-question generator agent
f'''You are an expert data analysist.
Your task is to write a comprehensive data science report to the given question by using
the files/documents listed below.
↩→
In order to do this, you have to first suggest multiple data analysis questions that
should be answered to write the report.
↩→
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Question
{question}
# Your task
- Suggest multiple factoid data analysis questions that are required to write the report
really well.
↩→
- All the questions should be well-answered using the given data.
- All questions should be answered independently.
- Generate as much as you can.
- Return in valid JSON format:
Questions = {'question': str}
Return: list[Questions]'''
Listing 58 | Prompt used for generating initial sub-questions.
Before we generate initial data science report 𝑅for deep data research task, DS-STAR+ first generate
initial sub-questions { 𝑓0
𝑖}𝑀0
𝑖=1 using the above prompt. Here, our sub-agent Agenerator takes {𝑑𝑖}𝑁
𝑖=1 and
the open-ended user query 𝑞as inputs.
f'''You are an expert data analysist.
Your task is to complement the given data science report of the given question.
In order to do this, you have to suggest supplementary multiple data analysis questions
that can strengthen to the report.
↩→
# Given data: {filenames}
{filenames #1}
{summaries #1}
...
{filenames #N}
{summaries #N}
# Given data science report:
{report}
# Question
{question}
# Your task
- Suggest multiple factoid data analysis questions that are required to complement the
report.
↩→
- All questions should contain new information that is not included in the report.
- All the questions should be well-answered using the given data.
- All questions should be answered independently.
- Return in valid JSON format:
80


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
Questions = {'question': str}
Return: list[Questions]'''
Listing 59 | Prompt used for generating sub-questions for report refinement.
To refine the generated data science report, DS-STAR+’s Agenerator takes 𝑅as an additional input,
and the agents is guided to generate sub-questions that can complement the given data science report.
M.2. Writer agent
f'''You are an expert data analysist.
Your task is to write a **comprehensive data science report** to the given question by
using the data and some relevant informations listed below.
↩→
# Relevant informations:
{Sub-Question #1}
{Answer #1}
...
{Sub-Question #M_0}
{Answer #M_0}
# Question that you have to write a comprehensive data science report:
{question}
# Your task:
- The report should be grounded to the given relevant informations.
- For the citation, use the Sub-Question number as a citation number which is in 1 -
{len(subquestions)}.
↩→
- The data science report should be relevant to given question, should be comprehensive,
and should be insightful.
↩→
- The data science report should have nice structure, good readability, and should be
professional.
↩→
- Write a very comprehensive data science report to the given above question.'''
Listing 60 | Prompt used for generating initial report.
When generating an initial data science report, as shown above, DS-STAR+’s Awriter takes { 𝑓0
𝑖, 𝑎0
𝑖}𝑀0
𝑖=1
and the open-ended user query as inputs and is guided to generate a comprehensive data science
report based on the given relevant information.
f'''You are an expert data analysist.
Your task is to complement the given data science report of the given question by using
the some relevant informations listed below.
↩→
Relevant informations:
{Sub-Question #1}
{Answer #1}
...
{Sub-Question #M_k}
{Answer #M_k}
# Given data science report:
{report}
# Question that you have to write a comprehensive data science report:
{question}
# Your task:
- Do not modify the given report a lot. Just try to add new information.
81


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
- The report should be grounded to the given relevant informations.
- Cite with alphabet. For the citation, use the Sub-Question number as a citation
alphabet (e.g., cite with [a] for the Sub-Question 1).
↩→
- The data science report should be relevant to given question, should be comprehensive,
and should be insightful.
↩→
- The data science report should have nice structure, good readability, and should be
professional.
↩→
- Complement the give data science report to the given above question.\n"'''
Listing 61 | Prompt used for refining the report.
When refining the data science report, as shown above, DS-STAR+’s Awriter takes { 𝑓𝑘
𝑖, 𝑎𝑘
𝑖}𝑀𝑘
𝑖=1, the
open-ended user query 𝑞, and the original report 𝑅as inputs and is guided to refine 𝑅based on the
given relevant information.
82
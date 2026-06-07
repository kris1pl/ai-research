C. Algorithms
C.1. Algorithm of DS-STAR
Algorithm 1 DS-STAR
1: Input: query 𝑞, data files D, maximum number of refinement round 𝑀
2: # Analyzing data files
3: for 𝑖= 1 to 𝑁do
4:
𝑠𝑖
desc = Aanalyzer(D𝑖)
5:
𝑑𝑖= exec(𝑠𝑖
desc)
6: end for
7: # Iterative plan generation and verification
8: 𝑝0 = Aplanner(𝑞, {𝑑𝑖}𝑁
𝑖=1)
9: 𝑠0 = Acoder(𝑝0, {𝑑𝑖}𝑁
𝑖=1)
10: 𝑟0 = exec(𝑠0)
11: 𝑝= {𝑝0}
12: for 𝑘= 0 to 𝑀−1 do
13:
𝑣= Averifier(𝑝, 𝑞, 𝑠𝑘, 𝑟𝑘)
14:
if 𝑣= sufficient then
15:
break
16:
else if 𝑣= insufficient then
17:
𝑤= Arouter(𝑝, 𝑞, 𝑟𝑘, {𝑑𝑖}𝑁
𝑖=1)
18:
if 𝑤∈{0, · · · , len(𝑝) −1} then
19:
𝑙= 𝑤−1
20:
else if 𝑤= Add Step then
21:
𝑙= 𝑘
22:
end if
23:
𝑝←{𝑝0, · · · , 𝑝𝑙}
24:
𝑝𝑙+1 = Aplanner(𝑝, 𝑞, 𝑟𝑘, {𝑑𝑖}𝑁
𝑖=1)
25:
𝑝←{𝑝0, · · · , 𝑝𝑙, 𝑝𝑙+1}
26:
𝑠𝑘+1 = Acoder(𝑝, 𝑞, 𝑠𝑘, {𝑑𝑖}𝑁
𝑖=1)
27:
𝑟𝑘+1 = exec(𝑠𝑘+1)
28:
end if
29: end for
30: Output: Final solution 𝑠
19


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
C.2. Algorithm of DS-STAR+
Algorithm 2 DS-STAR+
1: Input: query 𝑞, data files D, maximum number of refinement round 𝐾
2: # Analyzing data files
3: for 𝑖= 1 to 𝑁do
4:
𝑠𝑖
desc = Aanalyzer(D𝑖)
5:
𝑑𝑖= exec(𝑠𝑖
desc)
6: end for
7: # Initial sub-question generation
8: { 𝑓0
𝑖}𝑀0
𝑖=1 = Agenerator(𝑞, {𝑑𝑖}𝑁
𝑖=1)
9: {𝑎0
𝑖}𝑀0
𝑖=1 = DS-STAR({ 𝑓0
𝑖}, D)
10: # Initial report writing
11: 𝑅= Awriter(𝑞, { 𝑓0
𝑖, 𝑎0
𝑖}𝑀0
𝑖=1)
12: # Iterative refinement
13: for 𝑘= 1 to 𝐾do
14:
{ 𝑓𝑘
𝑖}𝑀𝑘
𝑖=1 = Agenerator(𝑞, {𝑑𝑖}𝑁
𝑖=1, 𝑅)
15:
{𝑎𝑘
𝑖}𝑀𝑘
𝑖=1 = DS-STAR({ 𝑓𝑘
𝑖}, D)
16:
𝑅←Awriter(𝑞, 𝑅, { 𝑓𝑘
𝑖, 𝑎𝑘
𝑖}𝑀𝑘
𝑖=1)
17: end for
18: Output: Final data science report 𝑅
20


DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries
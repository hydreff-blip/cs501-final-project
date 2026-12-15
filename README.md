# cs501-final-project
_This repository contains file for KSE 2026 Programming and Computing Basics course final project by Ivan Bratyshchenko.\
Date of oral exam: 18.12 (Fri)_

The data used in this analysis come from a study by V. M. Savage and G. B. West __"A quantitative, theoretical framework for understanding mammalian sleep"__. This study aims to __predict sleep time of mammals as a function of body and brain mass__, explaining why a mouse sleeps approximately 14 hours per day while elephants - only 3.5 hours. This dataset can be freely accessed via __Kaggle__: https://www.kaggle.com/datasets/pereyrax/msleep-mammals-sleep-dataset

## How to run the analysis

To work with the code, first of all clone the repository onto your device. After that, run __scripts/main.py__. Built-in menu will further navigate you to differents parts of this project.

This dataset is composed of __83 rows and 11 columns__. One row represents one animal genus (all 83 rows are unique, no repeats). The columns contain the following values:
| | |
|:-------|:---------------------|
| name | common name of an animal |
| genus | genus name in Latin |
| vore | is an animal carnivorous, herbivorous, insectivorous, or omnivorous |
| order | order name in Latin |
| conservation | the conservation status of an animal |
| sleep_total | total amount of sleep per day, hr |
| sleep_rem | REM (rapid eye movement) sleep time, hr |
| sleep_cycle | duration of a sleep cycle, hr |
| awake | total awake time, hr |
| brainwt | brain weight, kg |
| bodywt | body weight, kg |

## 5 questions
**1. What are the min, max, mean and median of your numeric columns?**

| | sleep_total | sleep_rem | sleep_cycle | awake | brainwt | bodywt |
|:-|:-|:-|:-|:-|:-|:-|
| mean | 10.433735 | 1.875410 | 0.439583 | 13.567470 | 0.281581 | 166.136349 |
| min | 1.900000 | 0.100000 | 0.116667 | 4.100000 | 0.000140 | 0.005000 |
| max | 19.900000 | 6.600000 | 1.500000 | 22.100000 | 5.712000 | 6654.000000 |
| median | 10.100000 | 1.500000 | 0.333333 | 13.900000 | 0.012400 | 1.670000 |

**2. Which are the top 3 and bottom 3 rows by a numeric column?**

TOP-3 by total sleep time:\
1 Little brown bat (Myotis) - 19.9 hrs\
2 Big brown bat (Eptesicus) - 19.7 hrs\
3 Thick-tailed opposum (Lutreolina) - 19.4 hrs\
...\
81 Horse (Equus) - 2.9 hrs\
82 Pilot whale (Globicephalus) - 2.7 hrs\
83 Giraffe (Giraffa) - 1.9 hrs

**3. How many rows per category, and the mean of a numeric column per category?**\
_You can see the respective plot in results/sleep_time_vore_bar.png_

|vore|rows|mean total sleep time, hr|
|-|-|-|
|herbivores|32|10.378947|
|omnivores|20|9.509375|
|carnivores|19|14.940000|
|insectivores|5|10.925000|

**4. How many rows meet a condition you choose? What % of all rows?**\
Condition - total sleep time >= 12 hrs.\
Number of rows - 31 (37%).

**5. Are two numeric columns related?**
Question: is there a correlation between sleep cycle duration and total sleep time?\
Answer: yes, to some extent (Pearson correlation coefficient -0.4737, which signals about mild inverse correlation).

### My own research
1. How many carnivores, herbivores, omnivores and insectivores are in each conservation category?

There are 6 conservation categories in the dataset:
- Domesticated: Have been selectively bred over many generations so they are adapted to live alongside humans.
- Least Concern (LC): Widespread and abundant populations with little immediate threat of extinction.
- Conservation Dependent (CD): Rely on active, ongoing human conservation programs to avoid becoming threatened with extinction.
- Near Threatened (NT): Close to qualifying for a threatened category in the near future.
- Vulnerable (VU): High risk of extinction in the wild.
- Endangered (EN): Very high risk of extinction in the wild.

Among all 83 rows, 29 lack values for conservation column. Having excluded them, we get the following contingency table:

| | carni | herbi | insecti | omni |
|:-|:-|:-|:-|:-|
| conservation dependent | 1 | 1 | 0 | 0 |
| domesticated | 2 | 7 | 0 | 1 |
| endangered | 1 | 2 | 1 | 0 |
| least concern | 5 | 10 | 2 | 8 |
| near threatened | 1 | 3 | 0 | 0 |
| vulnerable | 4 | 3 | 0 | 0 |

_You can also see the respective grouped bar plot in results/diet_types_conservation.png_

2. Is there a relationship between brain weight and total sleep time?
Anomg 83 rows of the table, only 56 contained values for brain weight, so to perform this analysis, the table was substantialy filtered. There is a small negative correlation (Pearson coefficient -0.3605) between these two parameters.

_You can also see the respective grouped bar plot in results/scatter_sleep_time_brainweight.png_


## Conclusion
1. The data clearly shows that there is some relationship between mammal size and sleep duration; nevertheless, this relationship is seemingly non-linear and requires regression analysis with multiple predictors. Overall, heavier mammals with bigger brains seem to sleep less than the small ones. 
2. Herbivores have the largest amount of domesticated genera in the dataset, which explains why there are much more data on herbivores in the dataset (it's a lot easier to collect data on domesticated species than on endangered ones).
3. At the same time, herbivores sleep less on average than mammals of every other diet type. My far-stretched guess is that prey may have evolved to be alert to avoid predators, thus the shorter sleep time.


## Problems
1. I had a problem merging separate tables that I fixed by using pd.concat function
2. At first I was struggling correlation between brain weight and total sleep time because there is a lot of missing values in the brainwt column
3. Writing the friendly message function was a bit tricky, I understood that I didn't master functions as well as I thought I did. The hardest part was probably the temination of the code, I tried to implement it using 'break' function and had no idea why it didn't work.
4. Sometimes when I imported functions into main.py a strange thing happened: when I inserted the function further in the code, after pressing 'Run Python file' the function was executed before any other lines of code.\
_Example:_
```pyhton
from explore import explore
from five_questions import questions

print("Hi! Welcome to my mammalian sleep exploration project! I'll give you an overview of the data from msleep dataset.")
while True:
    which_part = input("Which part of the project would you like to see?\n 1 - quick stats\n 2 - answers to 5 questions\n 3 - plots\n 4 - my own research\n (press Enter to exit)\n")
    if which_part == "1":
        explore()
    elif which_part == "2":
        questions()
```
After pressing 'Run' function questions() was executed before print and input. I have no idea why this was happening, I solved it by just renaming the functions and somehow that worked.

Still, while doing this project I used absolutely zero AI and I'm tremendously proud of it!
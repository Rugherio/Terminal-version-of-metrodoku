
# METRODOKU

> [!IMPORTANT]
> MetroDoku is an unofficial, non-commercial fan project made for CS50P. It is not affiliated with or endorsed by [métrodoku](https://metrodoku.fr/)

#### Description:

## What it is
My project is called "MetroDoku". It is inspired by an online game called "métrodoku" (https://metrodoku.fr/). With what I have learned in CS50P, I thought myself capable of reproducing the game to a certain extent and allowing it to be played in the terminal.

The game is a 3x3 grid. Each column (A, B, C) and row (1, 2, 3) has a question about Paris metro stations, for example question A "Station's name contains 'Saint'" and question 1 "Is connected to the RER". To fill the cell A1, you need to name a Paris metro station that answers both its row and column questions. You win the game by filling all nine cells before you run out of lives. You lose one life when you make a wrong guess.

## Features
- A new random grid is generated every game. Column and row questions are selected randomly from a pool of 19 questions about the 314 Paris metro stations.

> [!IMPORTANT]
> This list does not include the stations opened in 2024 and 2025 with the line 14 extension: Saint-Denis Pleyel, Hôpital Bicêtre, Villejuif–Gustave Roussy, L'Haÿ-les-Roses, Chevilly-Larue, Thiais–Orly and Aéroport d'Orly.

- Every grid is guaranteed to be solvable: each column-row question pair has at least 3 possible answers.
- Typo tolerance: misspelled station names (missing accents, hyphens or letters) are matched to the closest real station.
- Reset and give up commands are available at any point in the game.
- When the game is lost or the player gives up, up to 5 answers for each of the unguessed cells are shown.

## Project structure
```
final_project/
├── metro_paris
│   ├── metro_file_creation.py          # program used to create metro_paris.csv
│   └── metro_paris.csv                 # csv with Paris metro information
├── project.py                          # the game
├── questions_answers
│   ├── __init__.py
│   ├── question_compatibility.py       # analyses compatibility between questions
│   └── questions.py                    # the questions and their answers
├── README.md
├── requirements.txt
└── test_project.py                     # pytest tests
```

## Installation
First, you need to install all the requirements with:
```
pip install -r requirements.txt
```
Secondly, in the `metro_paris` directory, execute:
```
python metro_file_creation.py
```
to create `metro_paris.csv`. Without it, the game will not work.

## How to run it
In the `final_project` directory:
1. To start the game:
```
python project.py
```
2. To run the tests:
```
pytest test_project.py
```
3. To view the compatibility analysis, run from the `questions_answers` directory:
```
python question_compatibility.py
```

## How to play

When you start the game, the grid should appear in your terminal with a welcome message presenting the rules and your options, and a prompt `Action:` where you can type your move. Questions are displayed at the beginning of each column and row; empty cells display their name (A1, A2, A3, B1, [...], C3).

What you type in `Action:` ---> the result
- `A1 Ternes` ---> guess "Ternes" for the cell A1
- `reset` ---> start the game with a new grid; it resets your questions, guesses and lives
- `give up` ---> end the game and show examples of answers for the cells you didn't guess

**Making a guess**

Type the cell name followed by a station name, e.g. `A1 Ternes`. The space is optional: `a1ternes` also works. Cell names and stations are case-insensitive.
Following your guess, there are two possible outcomes:
1. If the station answers both questions, it is placed on the grid, and a message tells you how many cells are left to guess.
2. If it doesn't, you lose one life and the game tells you how many you have left.

**Invalid input**

If you enter an invalid input, the game will ask again without costing you a life. An input is considered invalid if it has one or more of the following characteristics:
- a cell not present in the grid
- a name that does not correspond to a Paris metro station
- a cell that you already guessed
- a station that you already put in the grid
- anything that does not resemble a guess and is not "give up"/"reset".

**Typos**

The game has a tolerance for misspelling (as I struggle with this myself).
If, for example, you make a guess and the station you typed has some spelling errors, don't worry: the program will recognize the station you meant and will use its correct spelling.
For example, if you type `segur`, the game will recognize that you wanted to type `Ségur`.
Another example: `saint germain des pres` becomes `Saint-Germain-des-Prés`.

**End of the game**

The game ends when:
- you guess all 9 cells, meaning that you won
- you lose all 3 of your lives
- you type `give up`

In the last two cases, the game shows how many stations you guessed correctly and up to 5 possible answers for each empty cell.

> [!TIP]
> The same station can be an answer for multiple cells, but you can only add it once. Each cell has at least 3 stations as answers, but if all of one cell's answers are already used elsewhere, you cannot fill it anymore and will be forced to `give up`. You will need to think before placing a station that fits several cells.


## Files

### metro_paris/metro_file_creation.py

The purpose of this program is simple. It loads the Paris metro dataset that comes with the [great_tables](https://posit-dev.github.io/great-tables/) package and saves it as `metro_paris.csv` using pandas.
In `metro_paris.csv`, each row is a station with the following characteristics: name, caption (a secondary name, e.g. "Le Marais" for Saint-Paul), metro lines, RER/tramway/Transilien/other connections, latitude, longitude, location (Paris arrondissement or suburban town) and passengers.
For more information on the definition of each parameter, please see the great_tables documentation (https://posit-dev.github.io/great-tables/reference/data.metro.html).

### questions_answers/questions.py

It contains the question pool with all their respective answers.

- `open_metro()` reads `metro_paris.csv` and returns a list of dictionaries, one per station.

- Each question is a function that takes the station list and returns a tuple composed of the question text and the list of the stations that answer it. All the questions filter their answers on the appropriate column of the CSV:
    - **lines:** one line only, exactly two lines, two or more, three or more, on a "bis" line, on a line of a given colour (green, blue, violet/pink, red/yellow) and on line eleven (this line wasn't part of any of the colour categories cited, so I added it on its own)
    - **connections:** connected to the RER, connected to the tramway, is a train station
    - **location:** in Paris, outside Paris
    - **name:** one word, two words, three or more words (e.g. "Rue du Bac" is 3 words), contains "Saint"
- `check_common_lines()` is a helper function that returns the metro lines a station shares with a given list of lines.
- `q_answers()` calls all 19 question functions and returns them as a list of dictionaries, where one dictionary corresponds to:
`{"description": question text, "answers": list of stations}`.

### project.py
`main()` runs the game from start to finish. It loads the stations with `open_metro()` and builds the questions with `q_answers()`. The game variables are built with `new_game_state()`, which is a dictionary holding the remaining lives (3) and the value of each cell, which is `None` until guessed.
`station_name_dic` is a dictionary that links every station name in lowercase to its correctly spelled counterpart and is used to correct the player's spelling.

The game then repeats the same cycle: it asks the player for an answer, checks it, applies it, updates the score and reprints the grid. This continues until all 9 cells have been guessed, the player loses all lives, or the player types "give up".

**Building the grid**

- `chose_q()` chooses the questions randomly.
1. It randomly picks 3 questions, assigns them a place in the columns and excludes them from the total question pool.
2. From the remaining questions in the total pool, it builds a pool of questions that are compatible with all 3 column questions. Two questions are considered compatible when they have at least 3 answers in common (`MINIMAL_COMMON_POOL_OF_ANSWERS`).
3. If at least 3 compatible questions exist, it randomly chooses 3 of them and assigns each of them a place in the rows. If there are fewer than 3 compatible questions, or none at all, `chose_q()` starts over with another set of column questions.

**Displaying**

- `table_making()` builds the grid with `tabulate`. For each cell, `display_name_value()` shows either its name (corresponding to its index) or, if it was guessed, the player's guess.

- `answers_display()` builds the table of example answers shown if the player loses or gives up (up to 5 randomly chosen answers per empty cell).

- `find_cells_to_guess()` and `find_cells_guessed()`, as their names indicate, return the empty and filled cells.

**Reading the player's input**

`get_user_choice()` asks the user for input until it gets a valid one:
- `is_reset()` and `is_give_up()` detect if the input is one of the two commands.
- Anything else will be considered a guess and checked by `is_valid()`:
    - `separate_cell_station()` determines which part of the user input is the cell and which is the station, using a regular expression. If the input doesn't look like a guess, it prints a help message.
    - `is_real_station()` uses `difflib.get_close_matches()` to match the station typed by the user to the closest real station name (similarity cutoff: 0.7) in `station_name_dic` and returns its correct spelling, or `None` if nothing is close. That's how the game detects whether a station is in Paris or not.
    - `verify_cell()` checks that the cell exists in the grid and that it is still empty.
    - `station_guessed()` checks that the station entered is not already in the grid.

    `is_valid()` collects every problem found and prints one error message per problem, so the player sees all of their mistakes at once. If there is at least one error, the player will be asked again for input.


**Applying a guess**

For example, if the player types `A1 ternes`:
- `give_common_answers()` returns a list with the common answers between column question A and row question 1.
- `verify_station()` checks that the correctly spelled version of the station, "Ternes", is in the common answers list.
- If it is, `add_guess()` will add the guess to the grid in the cell indicated by the user.
- If it isn't, the player loses a life.

**End of the game**

- `game_completed()` returns `True` if all 9 cells are filled.

- `game_lost()` returns `True` if the lives reach 0. When the player types "give up", the lives are set to 0, thus ending the game the same way as a loss.


### questions_answers/question_compatibility.py

This program's purpose is to tell if the grid is solvable and if `chose_q()` can get stuck in an infinite loop. `chose_q()` searches for a combination of questions that makes a solvable grid and doesn't stop until it finds one, but if none exists it will search forever and the program will be stuck in an infinite loop. It is therefore essential to know the compatibility between questions and how many solvable grids exist.

 - `verify_compatibility_between_questions()` prints a table showing, for every question, its number of answers, how many questions it is compatible with and the number of answers it has in common with each question. With the current dataset (`metro_paris.csv`) and current pool of 19 questions, every question is compatible with at least 7 other questions.

 - `verify_nmbr_of_valid_column_sets()` tests if every possible combination of 3 questions from the total question pool has a pool of at least 3 compatible questions, where each question is compatible with each of the first 3 questions.
 where a question is considered compatible if it has at least 3 answers in common (`MINIMAL_COMMON_POOL_OF_ANSWERS`).
 The function prints the number of combinations for which this is true.
 With the current dataset (`metro_paris.csv`) and current pool of 19 questions, there are 969 possible combinations of 3 questions. All 969 combinations meet the criteria tested, meaning that `chose_q()` will never get stuck.

 The two functions offer visibility on how `chose_q()` behaves with the dataset (`metro_paris.csv`) and the pool of questions. Additionally, if in the future anyone wants to add stations to the dataset or questions, I strongly advise running this file to see the changes before playing MetroDoku.

### test_project.py

The tests run with pytest and cover both files:
- **questions.py:** for each question, it checks one station that should be in the answers and one that shouldn't. Example: for the question "Is connected to the RER", Gare du Nord is a good answer, Bastille isn't.

- **project.py:** every function is tested except `main()` and `get_user_choice()`, because they need user input.
The main tests are the following:
    - `new_game_state()` and `add_guess()` were tested first, as they are reused in other test functions.
    - `chose_q()` never picks the same question twice, and each column-row question pair has at least 3 possible answers.
    - the spelling correction: Paris metro stations are corrected, while other words/non-Paris metro stations aren't.
    - invalid inputs raise `ValueError`
    - `answers_display()` never shows more than 5 answers per cell and displays only valid answers


## Design choices

**Minimal common pool of answers**

The common pool of answers dictates the difficulty of the game, as the same answer can be valid for different cells. For example, if all 3 answers for the cell A1 are present in other cells, you cannot guess A1 anymore, therefore you cannot complete the grid anymore and are forced to "give up". Certain question combinations had a pool of common answers of 1 or 2, and it made the game much too difficult. To overcome this, I decided to introduce a "minimal common pool of answers" and found that 3 was a good parameter, as it puts the player in far fewer situations where one guess can make him/her unable to complete the game, while obliging the player to think strategically before guessing.

**How to randomly choose questions**

In the first versions of `chose_q()`, the column questions were chosen first, then the row questions one at a time, and each question was removed from the total pool of questions, without retrying with another set of column questions in case no compatible trio of row questions was found. Given the way I designed the questions, I assumed they were going to be compatible with most of each other. `chose_q()` was built on the assumption that, no matter the combination of three questions for the columns, it would always find 3 other questions compatible with them.
At that time, I must admit, I hadn't checked the compatibility between questions and the number of solvable grids. So there was the possibility that one set of column questions had no valid match, and this would have made the program crash. I tried to provoke this crash by running `chose_q()` 10,000 times in pytest, but it never happened. This, however, was no evidence that a crash couldn't happen. I completely got rid of this possibility by changing `chose_q()` so that it searches for a combination of questions that makes a solvable grid and doesn't stop until it finds one. From this solution emerged another problem: what if only a few sets of column questions had compatible row questions? This possibility meant that `chose_q()` could look for a valid grid for a long time, making the game slower to start. I decided to verify whether this could be true and designed `question_compatibility.py`. The program confirmed that, with my current questions and dataset, there was no such risk and that every grid displayed was guaranteed to be solvable.

**Typo tolerance**

This feature was absolutely necessary, or else the game would have been unplayable. MetroDoku recognizes a valid guess because it finds the guess in the answers. This process is spelling- and case-sensitive. To work around this, I decided that the user's guess would first need to be corrected (with `is_real_station()`) and then compared to the answers.


## Possible improvements

**`chose_q()`**

Let's imagine that we add a certain number of questions to the question pool and that not all the sets of column questions are valid. For now, `chose_q()` could test the same invalid set twice and slow the start of the game. To fix this, we could create a list where each element is a combination of 3 questions and test one random combination at a time. An invalid combination would be excluded from the possible choices, and the function would only look at the combinations not yet tested.

**Instantly lose the game when a cell can't be filled anymore**

In this version of the game, nothing tells the player that a cell can't be filled anymore during the course of the game. It would be useful to add a function that checks precisely this. It would print a warning message when a cell has only one possible answer remaining. When all the answers of one cell are elsewhere on the grid, it would end the game the same way a loss or a "give up" does.



## Acknowledgements

- [métrodoku](https://metrodoku.fr/) the original game that inspired this project.
- The Paris metro dataset from the [great_tables](https://posit-dev.github.io/great-tables/) package

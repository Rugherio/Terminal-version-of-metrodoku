
import re
from tabulate import tabulate
from questions_answers.questions import q_answers, open_metro
import random
import difflib


MINIMAL_COMMON_POOL_OF_ANSWERS = 3

CELL_NAMES = ["A1", "A2", "A3", "B1","B2", "B3", "C1", "C2", "C3"]

def main():
    # Loading data
    metro:list = open_metro()
    answers: list = q_answers(metro) # list of dicts [{"description":question description, "answer": answer list}, {...}, ...]
    game_variables = new_game_state()
    station_name_dic = {station["name"].lower(): station["name"] for station in metro}

    # Starting the game
    while True: #loop over grids
        questions = chose_q(answers)
        print(table_making(questions, game_variables))
        print(
            f"""
            Welcome to MetroDoku!
            To win the game you need to complete the grid with the name of a
            Paris metro station that answers the question from both columns and rows
            You have three lives, meaning that if you enter a wrong station
            you lose one life. You lose the game if you make three wrong guesses.
            You cannot put the same station twice.
        """)
        print(
            f"""
            Below are your options, please type your choice in the terminal.
            At any time you can reset the questions by typing "reset"
            or if you run out of answers you can end the game with "give up"
            To make a guess type the name of the cell you want to complete
            with the name of the station
        """)

        while game_completed(game_variables) == False and game_lost(game_variables) == False : #loop over turns

            user_choice:str = get_user_choice(station_name_dic, game_variables) #check that the input is valid, that the station and cell typed in exist,
                                                                                #check that the user is not trying to guess a cell or a station already guessed
            if is_reset(user_choice):
                game_variables = new_game_state()
                break

            elif is_give_up(user_choice):
                game_variables["lives"] = 0
                break

            cell, station = user_choice

            if verify_station(cell, station, questions):
                add_guess(cell, station, game_variables)
                print(f"Good guess! you still have {len(find_cells_to_guess(game_variables))} more to guess")

            else:
                game_variables["lives"] -=1
                if game_variables["lives"] != 0:
                    print(f"Sorry, {station} is wrong, you lost one life, you still have {game_variables['lives']} ")
                elif game_variables["lives"] == 0:
                    print(f"Sorry, {station} is wrong, you just lost your last life")

            print(table_making(questions, game_variables), end="\n"*2)


        if game_completed(game_variables):
            print(
                f"""
                Congratulations you completed the grid!
                The Paris metro has no secrets for you!
                """
            )
            print()
            break

        if game_lost(game_variables):
            print(
                f"""
                You correctly guessed {len(find_cells_guessed(game_variables))} stations.
                Here are some examples of answers for the other stations:
                """
                )
            print(answers_display(questions, game_variables))
            print()
            break


# BUILDING THE GRID
def new_game_state() -> dict:
    game_variables = {
        "lives": 3,
        "cells_values": {cell: None for cell in CELL_NAMES}
    }
    return game_variables

# For the game to work the question from the columns and rows, one question from one category needs to be compatible
# with the 3 question from the other category.
# By compatibility it is intended that a row question and a column question have at least 3 answers in common.
def chose_q(answers: list) -> dict:
    q_rows_a: list = [] # question to define
    while len(q_rows_a) != 3:
        total_question_pool: list = [element for element in answers]
        qA, qB, qC = random.sample(total_question_pool, k=3) # assign random questions to the question cells of the table
        q_columns_a: list = [qA, qB, qC] #starting questions
        questions_compatible_with_columns = []

        for q_letter_a in q_columns_a:
            total_question_pool.remove(q_letter_a) # removing the question assigned from the total pool, so we can't have twice the same question

        for question in total_question_pool:
            compatibility = 0
            for q_letter_a in q_columns_a:
                common_answers = set(question["answers"]).intersection(q_letter_a["answers"])
                if len(common_answers) >= MINIMAL_COMMON_POOL_OF_ANSWERS:
                    compatibility += 1
            if compatibility == 3:
                questions_compatible_with_columns.append(question)

        if len(questions_compatible_with_columns) >= len(q_columns_a):
            q_rows_a = random.sample(questions_compatible_with_columns, k=3)


    q1, q2, q3 = q_rows_a
    questions = {
        "A":qA,
        "B":qB,
        "C":qC,
        "1":q1,
        "2":q2,
        "3":q3,
    }
    return questions

# DISPLAYING
def table_making(questions:dict, game_variables:dict):
    table = tabulate(
        [
        ["MetroDoku <3"                , questions["A"]["description"]           , questions["B"]["description"]           , questions["C"]["description"]],
        [questions["1"]["description"] , display_name_value("A1", game_variables), display_name_value("B1", game_variables), display_name_value("C1", game_variables)],
        [questions["2"]["description"] , display_name_value("A2", game_variables), display_name_value("B2", game_variables), display_name_value("C2", game_variables)],
        [questions["3"]["description"] , display_name_value("A3", game_variables), display_name_value("B3", game_variables), display_name_value("C3", game_variables)]
    ],
    tablefmt="fancy_grid"
    )

    return table

def display_name_value(cell_name:str, game_variables:dict):
    value = game_variables["cells_values"][cell_name]
    return cell_name if value is None else value

# Based on the cells left to guess when the game is lost it display some of the corresponding answers
def answers_display(questions:dict, game_variables:dict) -> str:
    max_answers_to_display = 5
    cells_to_guess = find_cells_to_guess(game_variables)
    answers_to_remaining_questions:list = []
    for element in cells_to_guess:
        common_answers = give_common_answers(element, questions)
        nbr_answers = len(common_answers)
        if nbr_answers < max_answers_to_display:
            answers_to_remaining_questions.append([element, ', '.join(common_answers)])
        else:
            random_common_answers = random.sample(common_answers, k=max_answers_to_display)
            answers_to_remaining_questions.append([element, ', '.join(random_common_answers)])

    return tabulate(answers_to_remaining_questions, tablefmt="fancy_grid")

def find_cells_to_guess(game_variables:dict) -> list:
    cells_to_guess = [cell for cell, value in game_variables["cells_values"].items() if value is None]
    return cells_to_guess

def find_cells_guessed(game_variables:dict) -> list:
    cells_guessed = [cell for cell, value in game_variables["cells_values"].items() if value is not None]
    return cells_guessed

# READING INPUT
def get_user_choice(station_name_dic:dict,  game_variables:dict) -> str | tuple :
    while True:
        try:
            print()
            user_choice = input("Action: ").strip().lower()
            print()
            if is_reset(user_choice) or is_give_up(user_choice):
                return user_choice
            else:
                return is_valid(user_choice, station_name_dic, game_variables)

        except ValueError:
            continue

def is_reset(user_choice:str | tuple) -> bool:
    return True if user_choice in ["reset", "r"] else False

def is_give_up(user_choice:str | tuple) -> bool:
    return True if user_choice in ["give up", "g u"] else False

def is_valid(user_choice:str | tuple, station_name_dic:dict, game_variables:dict) -> tuple:
    verifications = []
    cell, station = separate_cell_station(user_choice)
    correct_station = is_real_station(station, station_name_dic)
    verifications.append(verify_cell(cell, game_variables))
    if correct_station is None:
        verifications.append(f"This station '{station}' isn't part of Paris metro stations.")
    else:
        verifications.append(station_guessed(correct_station, game_variables))

    error_messages = [message for message in verifications if message is not None ]

    if len(error_messages) == 0:
        return cell, correct_station

    else:
        print(*error_messages, sep="\n")
        raise ValueError

def separate_cell_station(user_choice:str | tuple) -> tuple:
    pattern = r"^([a-zA-Z]{1,2}\d{1,3})\s*([a-zA-Z].*)$"
    if matches := re.search(pattern, user_choice ):
        cell = str(matches.group(1)).upper()
        station = str(matches.group(2)).lower()
        return cell, station
    else:
        print("Your action is invalid.")
        print("To reset the grid type 'Reset'. ")
        print("You can end the game by typing 'give up'. ")
        print("If You want to make a guess type the name of the cell and the station name.")
        raise ValueError

def is_real_station(station:str, station_name_dic:dict):
    if correct_station := list(difflib.get_close_matches(station, station_name_dic.keys(), n=1, cutoff=0.7)):
        return station_name_dic[correct_station[0]]
    else:
        return None

def verify_cell(cell:str, game_variables:dict):
    error_message_invalid_cell = f"{cell} is not a valid cell."
    error_message_cell_guessed_already = f"You already guessed {cell}."

    if cell not in CELL_NAMES:
        return error_message_invalid_cell

    elif game_variables["cells_values"][cell] is not None:
        return error_message_cell_guessed_already
    else:
        return None

def station_guessed(station_guess:str, game_variables:dict):
    error_message_station_twice = f"You cannot put {station_guess} twice."
    if station_guess in game_variables["cells_values"].values():
        return error_message_station_twice
    else:
        return None


# APPLYING A GUESS
def verify_station(cell:str, station:str, questions:dict) -> bool:
    common_answers = give_common_answers(cell, questions)
    return True if station in common_answers else False

def give_common_answers(cell:str, questions:dict) -> list:
    cell_letter = cell[0]
    cell_number = cell[1]
    #return the common answers between the column and row question respectively referred with letter and number
    return sorted(set(questions[cell_letter]["answers"]).intersection(questions[cell_number]["answers"]))

def add_guess(cell:str, station:str, game_variables:dict) -> None:
    game_variables["cells_values"][cell] = station


# END OF GAME
def game_completed(game_variables) -> bool:
    return True if len(find_cells_guessed(game_variables)) == 9 else False

def game_lost(game_variables) -> bool:
    return True if game_variables["lives"] == 0 else False

if __name__ == "__main__":
    main()



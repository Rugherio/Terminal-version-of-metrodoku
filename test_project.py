
import pytest
from questions_answers.questions import (
    q_answers,
    open_metro,
    rer_connection,
    one_line,
    two_lines_or_more,
    two_lines,
    three_lines_or_more,
    tram_connection,
    is_train_station,
    one_wrd_name,
    two_wrd_name,
    three_up_wrd_name,
    has_saint_name,
    in_paris,
    outside_paris,
    is_bis_line,
    on_green_line,
    on_blue_line,
    on_violet_line,
    on_yellow_red_line,
    on_line_eleven,
)

from project import (
    MINIMAL_COMMON_POOL_OF_ANSWERS,
    CELL_NAMES,
    new_game_state,
    chose_q,
    table_making,
    display_name_value,
    answers_display,
    find_cells_to_guess,
    find_cells_guessed,
    is_reset,
    is_give_up,
    is_valid,
    separate_cell_station,
    is_real_station,
    verify_cell,
    station_guessed,
    verify_station,
    give_common_answers,
    add_guess,
    game_completed,
    game_lost,
)


metro: list = open_metro()
answers: list = q_answers(metro)
station_name_dic = {station["name"].lower(): station["name"] for station in metro}

# TESTING THE IF THE QUESTIONS HAVE THE RIGHT ANSWERS (from questions.py)
def test_rer_connection():
    assert "Gare du Nord" in rer_connection(metro)[1]
    assert "Bastille" not in rer_connection(metro)[1]

def test_one_line():
    assert "Pelleport" in one_line(metro)[1]
    assert "Bastille" not in one_line(metro)[1]

def test_two_lines_or_more():
    assert "Porte des Lilas" in two_lines_or_more(metro)[1]
    assert "Argentine" not in two_lines_or_more(metro)[1]

def test_two_lines():
    assert "Gare du Nord" in two_lines(metro)[1]
    assert "Bastille" not in two_lines(metro)[1]

def test_three_lines_or_more():
    assert "Bastille" in three_lines_or_more(metro)[1]
    assert "Gare du Nord" not in three_lines_or_more(metro)[1]

def test_tram_connection():
    assert "Porte de Versailles" in tram_connection(metro)[1]
    assert "Bastille" not in tram_connection(metro)[1]

def test_is_train_station():
    assert "Gare du Nord" in is_train_station(metro)[1]
    assert "Abbesses" not in is_train_station(metro)[1]

def test_one_wrd_name():
    assert "Bastille" in one_wrd_name(metro)[1]
    assert "Louis Blanc" not in one_wrd_name(metro)[1]

def test_two_wrd_name():
    assert "Louis Blanc" in two_wrd_name(metro)[1]
    assert "Bastille" not in two_wrd_name(metro)[1]

def test_three_up_wrd_name():
    assert "Gare du Nord" in three_up_wrd_name(metro)[1]
    assert "Louis Blanc" not in three_up_wrd_name(metro)[1]

def test_has_saint_name():
    assert "Porte de Saint-Cloud" in has_saint_name(metro)[1]
    assert "Stalingrad" not in has_saint_name(metro)[1]

def test_in_paris():
    assert "Gare du Nord" in in_paris(metro)[1]
    assert "Mairie d'Issy" not in in_paris(metro)[1]

def test_outside_paris():
    assert "Mairie d'Issy" in outside_paris(metro)[1]
    assert "Bastille" not in outside_paris(metro)[1]

def test_is_bis_line():
    assert "Bolivar" in is_bis_line(metro)[1]
    assert "Pereire" not in is_bis_line(metro)[1]

def test_on_green_line():
    assert "Bolivar" in on_green_line(metro)[1]
    assert "Pelleport" not in on_green_line(metro)[1]

def test_on_blue_line():
    assert "Pelleport" in on_blue_line(metro)[1]
    assert "Pereire" not in on_blue_line(metro)[1]

def test_on_violet_line():
    assert "Château-Landon" in on_violet_line(metro)[1]
    assert "Bolivar" not in on_violet_line(metro)[1]

def test_on_yellow_red_line():
    assert "Argentine" in on_yellow_red_line(metro)[1]
    assert "Pyrénées" not in on_yellow_red_line(metro)[1]

def test_on_line_eleven():
    assert "Pyrénées" in on_line_eleven(metro)[1]
    assert "Argentine" not in on_line_eleven(metro)[1]

# TESTING THE project.py FUCNTIONS
def test_new_game_state():
    game_variables = new_game_state()
    assert game_variables["cells_values"].keys() == {"A1", "A2", "A3", "B1","B2", "B3", "C1", "C2", "C3"}
    assert list(game_variables["cells_values"].values()) == [None, None, None, None, None, None, None, None, None]
    assert game_variables["lives"] == 3

def test_chose_q():
    questions = chose_q(answers)# {"letter/number" : {"description":question description, "asnwers": answer list},...}
    assert questions.keys() == {"A","B","C","1","2","3"}
    questions_name = [question["description"] for question in questions.values()]
    assert len(set(questions_name)) == len(questions_name) # checking that a question as not been chosen twice, a dict cannot be a set element
    for cell in CELL_NAMES:
        cell_letter = cell[0]
        cell_number = cell[1]
        comon_answers = sorted(set(questions[cell_letter]["answers"]).intersection(questions[cell_number]["answers"]))
        assert len(comon_answers) >= MINIMAL_COMMON_POOL_OF_ANSWERS # checking that each question as at least one answer


def test_table_making():
    questions = {"A":{"description":"QA"},"B":{"description":"QB"},"C":{"description":"QC"},"1":{"description":"Q1"},"2":{"description":"Q2"},"3":{"description":"Q3"}}
    game_variables = new_game_state()
    cells_text_start = ["QA", "QB","QC", "Q1","Q2", "Q3", "A1", "A2", "A3", "B1","B2", "B3", "C1", "C2", "C3"]
    for word in cells_text_start:
        assert word in table_making(questions, game_variables)

    add_guess("C1", "courcelles", game_variables)
    cells_text_during =  ["QA", "QB","QC", "Q1","Q2", "Q3", "A1", "A2", "A3", "B1","B2", "B3", "courcelles", "C2", "C3"]
    for word in cells_text_during:
        assert word in table_making(questions, game_variables)
    assert "C1" not in table_making(questions, game_variables)

def test_display_name_value():
    assert display_name_value("C1", {"cells_values":{"C1":None}}) == "C1"
    assert display_name_value("C1", {"cells_values":{"C1":"station"}}) == "station"

def test_answers_display():
    game_variables = new_game_state()
    questions = {
        "A":{"description":"QA", "answers":["renard"]},
        "B":{"description":"QB", "answers":["chamoit"]},
        "C":{"description":"QC", "answers":["ruggero", "camille", "norma", "yseult"]},
        "1":{"description":"Q1", "answers":["camille"]},
        "2":{"description":"Q2", "answers":["norma", "camille"]},
        "3":{"description":"Q3", "answers":["yseult","norma", "camille"]}
        }
    cells_guessed = {"A1":"chocolat", "A2":"éclair", "A3":"croissant", "B1":"table","B2":"chaise", "B3":"mer"}
    for cell, guess in cells_guessed.items():
        add_guess(cell, guess, game_variables)
    # left to guess C1, C2 and C3
    answers_left = ["yseult","norma", "camille"]
    answers_displayed = answers_display(questions, game_variables)
    for word in answers_left:
        assert word in answers_displayed
    assert answers_displayed.count("camille") == 3
    assert answers_displayed.count("norma") == 2
    assert answers_displayed.count("yseult") == 1
    assert "ruggero" not in answers_displayed

def test_answers_display_randomness():
    game_variables = new_game_state()
    questions = {
        "A":{"description":"QA", "answers":["renard"]},
        "B":{"description":"QB", "answers":["kayak", "chamoit","sky", "fly", "pie", "taxi", "cab", "pub", "carrot"]},
        "C":{"description":"QC", "answers":["ruggero", "camille", "norma", "yseult"]},
        "1":{"description":"Q1", "answers":["camille"]},
        "2":{"description":"Q2", "answers":["norma", "camille"]},
        "3":{"description":"Q3", "answers":["kayak", "chamoit", "sky", "fly", "pie", "taxi", "cab", "pub"]}
        }
    cells_guessed = {"A1":"chocolat", "A2":"éclair", "A3":"croissant", "B1":"table","B2":"chaise", "C1":"mer", "C2":"terre", "C3":"ciel"}
    for cell, guess in cells_guessed.items():
        add_guess(cell, guess, game_variables)
    # Cell left to guess B3 with 5 possible answers
    answers_pool = ["kayak", "chamoit", "sky", "fly", "pie", "taxi", "cab", "pub"]

    for _ in range(100):
        answers_displayed = answers_display(questions, game_variables)
        random_answers_pool = [answer for answer in answers_pool if answer in answers_displayed]
        assert len(random_answers_pool) == 5
        assert "carrot" not in answers_displayed


def test_find_cells_to_guess():
    game_variables = new_game_state()
    assert len(find_cells_to_guess(game_variables)) == 9
    cells_guessed = {"A1":"chocolat", "A2":"éclair", "A3":"croissant", "B1":"table","B2":"chaise", "B3":"mer"}
    for cell, guess in cells_guessed.items():
        add_guess(cell, guess, game_variables)
    assert len(find_cells_to_guess(game_variables)) == 3

def test_find_cells_guessed():
    game_variables = new_game_state()
    assert len(find_cells_guessed(game_variables)) == 0
    cells_guessed = {"A1":"chocolat", "A2":"éclair", "A3":"croissant", "B1":"table","B2":"chaise", "B3":"mer"}
    for cell, guess in cells_guessed.items():
        add_guess(cell, guess, game_variables)
    assert len(find_cells_guessed(game_variables)) == 6


def test_is_reset():
    assert is_reset("reset") == True
    assert is_reset("set") == False
    assert is_reset("res") == False

def test_is_give_up():
    assert is_give_up("give up") == True
    assert is_give_up("give") == False
    assert is_give_up("up") == False

def test_is_valid():
    game_variables = new_game_state()
    assert is_valid("C1 courcelles", station_name_dic, game_variables ) == ("C1", "Courcelles")
    assert is_valid("C1 Courcelles", station_name_dic, game_variables ) == ("C1", "Courcelles")
    assert is_valid("C1 Courceles", station_name_dic, game_variables ) == ("C1", "Courcelles")
    assert is_valid("c1 Courcelles", station_name_dic, game_variables ) == ("C1", "Courcelles")
    assert is_valid("c1courceles", station_name_dic, game_variables ) == ("C1", "Courcelles")

    with pytest.raises(ValueError):
        is_valid("ozue^fou&h", station_name_dic, game_variables)
    with pytest.raises(ValueError):
        is_valid("F1 Courcelles", station_name_dic, game_variables)
    with pytest.raises(ValueError):
        is_valid("A10 Courcelles", station_name_dic, game_variables)
    with pytest.raises(ValueError):
        is_valid("C1 Toulouse", station_name_dic, game_variables)

    add_guess("C1", "Courcelles", game_variables)
    with pytest.raises(ValueError):
        is_valid("C1 Courcelles", station_name_dic, game_variables)

def test_separate_cell_station():
    assert separate_cell_station("c1courcelles")  == ("C1", "courcelles")
    assert separate_cell_station("C1 courcelles")  == ("C1", "courcelles")
    assert separate_cell_station("F1 Toulouse")  == ("F1", "toulouse")
    assert separate_cell_station("C10 courcelles")  == ("C10", "courcelles")
    assert separate_cell_station("CC10 courcelles")  == ("CC10", "courcelles")
    assert separate_cell_station("C100 courcelles")  == ("C100", "courcelles")
    assert separate_cell_station("A1 oqzubova")  == ("A1", "oqzubova")

    with pytest.raises(ValueError):
        separate_cell_station("ozue^fou&h")
    with pytest.raises(ValueError):
        separate_cell_station("1C courcelles")
    with pytest.raises(ValueError):
        separate_cell_station("C 1 Courcelles")
    with pytest.raises(ValueError):
        separate_cell_station("CCC1 Courcelles")
    with pytest.raises(ValueError):
        separate_cell_station("C1000 Courcelles")


def test_is_real_station():
    assert is_real_station("Saint Sulpice", station_name_dic) == "Saint-Sulpice"
    assert is_real_station("saint-sulpice", station_name_dic) == "Saint-Sulpice"
    assert is_real_station("saint sulpice", station_name_dic) == "Saint-Sulpice"
    assert is_real_station("segur", station_name_dic) == "Ségur"
    assert is_real_station("eglise d auteil", station_name_dic) == "Église d'Auteuil"
    assert is_real_station("eglisedauteil", station_name_dic) == "Église d'Auteuil"

    assert is_real_station("Toulouse", station_name_dic) == None
    assert is_real_station("Musée d'Orsay", station_name_dic) == None

def test_verify_cell():
    game_variables = new_game_state()
    assert verify_cell("C1", game_variables) == None
    assert verify_cell("A10", game_variables) == "A10 is not a valid cell."
    assert verify_cell("F1", game_variables) == "F1 is not a valid cell."
    assert verify_cell("CC1", game_variables) == "CC1 is not a valid cell."
    assert verify_cell("A100", game_variables) == "A100 is not a valid cell."

    add_guess("C1", "Courcelles", game_variables)
    assert verify_cell("C1", game_variables) == "You already guessed C1."

def test_station_guessed():
    game_variables = new_game_state()
    assert station_guessed("Courcelles", game_variables) == None

    add_guess("C1", "Courcelles", game_variables)
    assert station_guessed("Courcelles", game_variables) == "You cannot put Courcelles twice."

def test_verify_station():
    questions = {
    "A":{"description":"QA", "answers":["renard"]},
    "B":{"description":"QB", "answers":["chamoit"]},
    "C":{"description":"QC", "answers":["ruggero", "camille", "norma", "yseult"]},
    "1":{"description":"Q1", "answers":["camille"]},
    "2":{"description":"Q2", "answers":["norma", "camille"]},
    "3":{"description":"Q3", "answers":["yseult","norma", "camille"]}
    }

    assert verify_station("C1" , "camille", questions) == True
    assert verify_station("C2" , "ruggero", questions) == False

def test_give_common_answers():
    questions = {
    "A":{"description":"QA", "answers":["renard"]},
    "B":{"description":"QB", "answers":["chamoit"]},
    "C":{"description":"QC", "answers":["ruggero", "camille", "norma", "yseult"]},
    "1":{"description":"Q1", "answers":["camille"]},
    "2":{"description":"Q2", "answers":["norma", "camille"]},
    "3":{"description":"Q3", "answers":["yseult","norma", "camille"]}
    }
    assert give_common_answers("C1", questions) == ["camille"]


def test_add_guess():
    game_variables = new_game_state()
    add_guess("C1", "Courcelles", game_variables)
    assert game_variables["cells_values"]["C1"] == "Courcelles"

def test_game_completed():
    game_variables = new_game_state()
    assert game_completed(game_variables) == False
    cells_guessed = {
    "A1":"chocolat",
    "A2":"éclair",
    "A3":"croissant",
    "B1":"table",
    "B2":"chaise",
    "B3":"vers",
    "C1":"mer",
    "C2":"terre",
    "C3":"ciel"
    }
    for cell, guess in cells_guessed.items():
        add_guess(cell, guess, game_variables)
    assert game_completed(game_variables) == True

def test_game_lost():
    game_variables = new_game_state()
    assert game_lost(game_variables) == False
    game_variables["lives"] = 0
    assert game_lost(game_variables) == True


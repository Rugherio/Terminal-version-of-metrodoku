
from pathlib import Path
import csv
import re

# In this file are stored all the questions of the metrodoku
# each question creates a pool of Paris metro staions that correspond to the question

P = Path(__file__).parent.parent/"metro_paris"/"metro_paris.csv"

PARIS_METRO_LINES = [
    "1", "2", "3", "3bis", "4", "5", "6", "7",
    "7bis", "8", "9", "10", "11", "12", "13", "14",
    ]


def open_metro() -> list:
    with P.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def q_answers(metro) -> list:
    list_a: list = [
    rer_connection(metro),
    one_line(metro),
    two_lines_or_more(metro),
    two_lines(metro),
    three_lines_or_more(metro),
    tram_connection(metro),
    is_train_station(metro),
    one_wrd_name(metro),
    two_wrd_name(metro),
    three_up_wrd_name(metro),
    has_saint_name(metro),
    in_paris(metro),
    outside_paris(metro),
    is_bis_line(metro),
    on_green_line(metro),
    on_blue_line(metro),
    on_violet_line(metro),
    on_yellow_red_line(metro),
    on_line_eleven(metro),
    ]
    return [{"description": element[0], "answers": element[1]}for element in list_a] #list of dicts [{"description":question description, "answers": answer list}



def check_common_lines(row: dict, stations_list: list) -> set:
    station_lines = set(row["lines"].split(", "))
    return station_lines.intersection(stations_list)

def rer_connection(metro: list) -> tuple:
    question: str = "Is connected to the RER"
    return question , [row["name"] for row in metro if row["connect_rer"] != ""]

def one_line(metro: list) -> tuple:
    question: str = "Has only one metro line"
    return question , [row["name"] for row in metro if re.search(r"^(\d|\d\d)(bis)?$", row["lines"])]

def two_lines_or_more(metro: list) -> tuple:
    min_lines = 2
    question: str = "Has two or more metro lines"
    return question , [row["name"] for row in metro if len(check_common_lines(row, PARIS_METRO_LINES)) >= min_lines]

def two_lines(metro: list) -> tuple:
    min_lines = 2
    question: str = "Has exactly two metro lines"
    return question , [row["name"] for row in metro if len(check_common_lines(row, PARIS_METRO_LINES)) == min_lines]

def three_lines_or_more(metro: list) -> tuple:
    min_lines = 3
    question: str = "Has three or more metro lines"
    return question , [row["name"] for row in metro if len(check_common_lines(row, PARIS_METRO_LINES)) >= min_lines]

def tram_connection(metro: list) -> tuple:
    question: str = "Is connected to the tramway"
    return question , [row["name"] for row in metro if row["connect_tramway"] != ""]

def is_train_station(metro: list) -> tuple:
    question: str = "Is a train station"
    return question , [row["name"] for row in metro if row["connect_other"] != "" and row["connect_other"] != "Funiculaire de Montmartre"]

def one_wrd_name(metro: list) -> tuple:
    word_limit = 1
    word_detector = r"(\sde\s)|(\set\s)|(\sdes\s)|(\sd')|(\sdu\s)|(\sla\s)|[A-ZÉ]"
    question: str = "Station's name is composed of only one word"
    return question , [row["name"] for row in metro if len(re.findall(word_detector, row["name"])) == word_limit]

def two_wrd_name(metro: list) -> tuple:
    word_limit = 2
    word_detector = r"(\sde\s)|(\set\s)|(\sdes\s)|(\sd')|(\sdu\s)|(\sla\s)|[A-ZÉ]"
    question: str = "Station's name is composed of exactly two words"
    return question , [row["name"] for row in metro if len(re.findall(word_detector, row["name"])) == word_limit]

def three_up_wrd_name(metro: list) -> tuple:
    word_limit = 3
    word_detector = r"(\sde\s)|(\set\s)|(\sdes\s)|(\sd')|(\sdu\s)|(\sla\s)|[A-ZÉ]"
    question: str = "Station's name has three or more words"
    return question , [row["name"] for row in metro if len(re.findall(word_detector, row["name"])) >= word_limit]

def has_saint_name(metro: list) -> tuple:
    st_name = r"(Saint)"
    question: str = "Station's name contains 'Saint'"
    return question , [row["name"] for row in metro if re.search(st_name, row["name"])]

def in_paris(metro: list) -> tuple:
    paris = r"(Paris)"
    question: str = "Is in Paris"
    return question , [row["name"] for row in metro if re.search(paris, row["location"])]

def outside_paris(metro: list) -> tuple:
    paris = r"(Paris)"
    question: str = "Is outside of Paris"
    return question , [row["name"] for row in metro if not re.search(paris, row["location"])]

def is_bis_line(metro: list) -> tuple:
    bis = r"(bis)"
    question: str = "Is on a 'bis' line (3bis, 7bis)"
    return question , [row["name"] for row in metro if re.search(bis, row["lines"])]

def on_green_line(metro: list) -> tuple:
    green_lines = ["3", "6", "7bis", "9", "12"]
    question: str = "Is on a green line (3, 6, 7bis, 9, 12)"
    return question , [row["name"] for row in metro if check_common_lines(row, green_lines)]

def on_blue_line(metro: list) -> tuple:
    blue_lines = ["2", "3bis", "13", "14"]
    question: str = "Is on a blue line (2, 3bis, 13, 14)"
    return question, [row["name"] for row in metro if check_common_lines(row, blue_lines)]

def on_violet_line(metro: list) -> tuple:
    violet_lines = ["4", "7", "8"]
    question: str = "Is on a violet/pink line (4, 7, 8)"
    return question, [row["name"] for row in metro if check_common_lines(row, violet_lines)]

def on_yellow_red_line(metro: list) -> tuple:
    yellow_red_line = ["1", "5", "10"]
    question: str = "Is on a red/yellow line (1, 5, 10)"
    return question , [row["name"] for row in metro if check_common_lines(row, yellow_red_line)]

def on_line_eleven(metro: list):
    question: str = "Is on line eleven"
    line_11 = ["11"]
    return question , [row["name"] for row in metro if check_common_lines(row, line_11)]



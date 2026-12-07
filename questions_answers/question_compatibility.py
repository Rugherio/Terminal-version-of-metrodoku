
from tabulate import tabulate
from questions import q_answers, open_metro
from itertools import combinations


# This programme give you the information the question compatibility with each other
# and how many combination of column questions have or no a corresponding set of row questions

MINIMAL_NBR_QUESTIONS_COMPATIBLE_COLUMNS = 3

MINIMAL_COMMON_POOL_OF_ANSWERS = 3


def main():
    metro = open_metro()
    answers = q_answers(metro)
    print(verify_compatibility_between_questions(answers))
    print(verify_nmbr_of_valid_column_sets(answers))


def verify_compatibility_between_questions(answers):
    answers_compatibility =[
        [
            "question description",
            "number of answers",
            "number of compatible questions",
            "number of common answer for each question"
        ]
    ]
    for question1 in answers:
        number_of_answer_compatible_for_each_question = []
        number_of_question_compatible = []
        for question2 in answers:
            common_answers = set(question1["answers"]).intersection(question2["answers"])
            number_of_answer_compatible_for_each_question.append(len(common_answers))
            if len(common_answers) >= MINIMAL_COMMON_POOL_OF_ANSWERS:
                number_of_question_compatible.append("1")

        answers_compatibility.append([question1["description"], len(question1["answers"]), len(number_of_question_compatible)-1, number_of_answer_compatible_for_each_question])

    table = tabulate(answers_compatibility, tablefmt="fancy_grid", headers="firstrow" )
    return table

def verify_nmbr_of_valid_column_sets(answers):
    column_sets = list(combinations(answers, r=3))
    valid_sets = 0
    for q_columns_a in column_sets:
        total_question_pool = answers.copy()
        questions_compatible_with_columns = []
        for q_letter_a in q_columns_a:
            total_question_pool.remove(q_letter_a)
        for question in total_question_pool:
            compatibility = 0
            for q_letter_a in q_columns_a:
                common_answers = set(question["answers"]).intersection(q_letter_a["answers"])
                if len(common_answers) >= MINIMAL_COMMON_POOL_OF_ANSWERS:
                    compatibility += 1
            if compatibility == 3:
                questions_compatible_with_columns.append(question)

        if len(questions_compatible_with_columns) >= MINIMAL_NBR_QUESTIONS_COMPATIBLE_COLUMNS:
            valid_sets += 1

    return f"There are {valid_sets} valid sets out of {len(column_sets)} possible column questions combinations"


if __name__ == "__main__":
    main()

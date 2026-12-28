
import pytest

from assistant.qa import answer


SUPPORTED_QUESTIONS = [
    # Casual leave - Section 4.1
    ("How many casual leaves are allowed per year?", "6", "4.1"),
    ("What is the maximum consecutive casual leave?", "3", "4.1"),
    ("Do unused casual leaves carry forward?", "lapse", "4.1"),

    # Earned leave - Section 4.2
    ("How many earned leaves do employees receive annually?", "21", "4.2"),
    ("How much earned leave is accumulated each month?", "1.75", "4.2"),
    ("What is the maximum earned leave carry forward?", "20", "4.2"),

    # Sick leave - Section 4.3
    ("How many sick leaves are provided yearly?", "9", "4.3"),

    # Marriage leave - Section 4.7
    ("How many days off are given for an employee's own marriage?", "3 days", "4.7"),

    # Hybrid work - Section 5.1
    ("How many days can employees work from home each week?", "3 days", "5.1"),
    ("Can employees work remotely on Wednesday?", "Wednesday", "5.1"),
    ("How long must new joiners work from the office?", "4 weeks", "5.1"),

    # Travel - Section 6.2
    ("What is the hotel reimbursement limit for G1 employees?", "3,000", "6.2"),
    ("What is the hotel reimbursement limit for G2 employees?", "4,000", "6.2"),

    # Expenses - Section 7.1
    ("Within how many days should expense claims be submitted?", "45 days", "7.1"),

    # Notice period - Section 8.1
    ("What is the notice period during probation?", "15 days", "8.1"),
    ("What is the notice period for confirmed G1 employees?", "45 days", "8.1"),
    ("What notice period applies to managers?", "90 days", "8.1"),

    # Laptop - Section 9.1
    ("How much RAM does a standard company laptop have?", "16 GB", "9.1"),
    ("How much RAM do software engineers receive?", "32 GB", "9.1"),

    # Parents insurance - Section 11.2
    ("What is the health insurance coverage for parents?", "2,00,000", "11.2"),

    # Counselling - Section 11.6
    ("How many free counselling sessions are available each year?", "8", "11.6"),

    # Probation - Section 13.1
    ("What is the normal probation period?", "6 months", "13.1"),

    # Exceptions - Section 25.1
    ("Who can approve exceptions to company policies?", "HR", "25.1"),
]


UNSUPPORTED_QUESTIONS = [
    "Does the company provide free international holidays?",
    "Does the company offer free driving lessons?",
    "Can employees bring their family members to the office?",
    "Does the company provide free smartphones?",
    "Does the company pay children's school fees?",
    "Does the company provide pet insurance?",
    "Are free foreign language classes available?",
]


@pytest.mark.parametrize(
    "question, expected_text, expected_section",
    SUPPORTED_QUESTIONS
)
def test_supported_questions(question, expected_text, expected_section):
    result = answer(question)

    assert isinstance(result, dict)
    assert expected_text.lower() in result["answer"].lower(), (
        f"Wrong answer for: {question}\n"
        f"Actual result: {result}"
    )

    assert (
        result["section"] is not None
        and result["section"].startswith(expected_section)
    ), (
        f"Wrong section for: {question}\n"
        f"Actual result: {result}"
    )


@pytest.mark.parametrize("question", UNSUPPORTED_QUESTIONS)
def test_unsupported_questions(question):
    result = answer(question)

    assert result == {
        "answer": "The handbook does not cover this. Please ask HR.",
        "section": None
    }, (
        f"Unsupported question received an incorrect answer: "
        f"{question}\nResult: {result}"
    )

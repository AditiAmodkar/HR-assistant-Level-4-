# AZ4C Campus Assignment, Level 4: HR Policy Assistant

## Project Overview

The HR Policy Assistant is a Python-based question-answering application that retrieves information from an employee handbook.

The application is designed to answer employee questions using only the information available in the handbook. It returns the relevant answer along with its section number so that users can verify the information.

If the handbook does not contain the requested information, the assistant returns:

`The handbook does not cover this. Please ask HR.`

This implementation uses custom keyword-based information retrieval and rule-based question-answering logic. It does not use an LLM or a separately trained machine-learning model at runtime.

## Features

- Retrieves relevant information from the HR handbook.
- Uses keyword matching and synonyms to handle differently phrased questions.
- Preserves handbook section numbers and titles.
- Uses relevance scoring to identify suitable answers.
- Returns a fallback response for unsupported questions.
- Excludes superseded Appendix A content.
- Includes custom test cases to evaluate answer correctness and fallback behaviour.

## Technologies Used

- Python 3.10+
- Regular Expressions
- Pytest
- Git and GitHub

## Project Structure

```text
HR-assistant-Level-4-/
│
├── assistant/
│   ├── __init__.py
│   ├── qa.py
│   └── llm.py
│
├── data/
│   └── generate.py
│
├── tests/
│   ├── test_extra.py
│   ├── test_hidden_simulation.py
│   └── test_sample.py
│
├── README.md
├── RESEARCH.md
├── requirements.txt
├── conftest.py
└── .gitignore
```

## 1. How to Run the Assistant

### Requirements

- Python 3.10 or newer
- Git
- A GitHub account

### Clone the repository

```bash
git clone https://github.com/AditiAmodkar/HR-assistant-Level-4-.git
```

### Open the project directory

```bash
cd HR-assistant-Level-4-
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Generate the handbook data

Use the email address provided in your assignment invitation:

```bash
python data/generate.py --me YOUR_EMAIL
```

Replace `YOUR_EMAIL` with your assigned email address.

### Run the assistant

Example:

```bash
python -c "from assistant.qa import answer; print(answer('How many casual leave days are allowed?'))"
```

Other example questions:

- How many casual leave days are allowed?
- What is the earned leave entitlement?
- What is the work from home policy?
- Does the company provide free international holidays?

### Run the tests

To execute the complete test suite:

```bash
python -m pytest -v
```

To run the additional test cases:

```bash
python -m pytest tests/test_extra.py -v
```

## 2. What Was Difficult and How I Solved It

One of the main challenges was retrieving the correct policy information from a long handbook containing numbered sections, tables, and similar topics.

To solve this, I implemented section-based handbook splitting. The `split_handbook()` function identifies numbered headings and stores each section's number, title, and content separately.

Another challenge was handling questions that were phrased differently from the handbook. I addressed this by implementing keyword matching, synonym handling, section rules, and relevance scoring.

I also needed to prevent the assistant from returning unsupported answers. For this, I implemented fallback conditions that return a predefined response when the retrieved content does not meet the required matching conditions.

The handbook also contained superseded information in Appendix A. I handled this by stopping handbook processing when Appendix A begins.

## 3. What I Would Improve With More Time

With more development time, I would like to:

- Improve retrieval accuracy for complex and two-part questions.
- Improve handling of ambiguous questions and similar policy sections.
- Expand the test set with more differently phrased and unsupported questions.
- Add a simple user interface so employees can ask questions without using the terminal.
- Explore an optional retrieval-augmented LLM approach while ensuring that answers remain grounded in the handbook.

## 4. AI Tools Usage Note

ChatGPT was used as a learning and development support tool during this assignment.

It helped me understand the assignment requirements, explore document chunking and retrieval approaches, clarify Python concepts, troubleshoot implementation errors, and improve project documentation.

I reviewed and tested the implementation during development and used it to understand the code.

The final application does not call ChatGPT, an LLM, or an external AI API at runtime. Its question-answering functionality is implemented using Python-based keyword matching, information retrieval, and rule-based logic.
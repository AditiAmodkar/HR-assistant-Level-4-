# Research Note – HR Policy Assistant

## 1. Chunking: How I Split the Handbook

I compared different ways of dividing the employee handbook so that the assistant could find relevant information without losing important policy details.

| Option | How it works | Good for | Problem I found |
|---|---|---|---|
| By section heading | Splits the handbook using numbered headings. | Keeps policy information and section numbers together. | Some sections contain multiple topics. |

| Fixed size (N words) with overlap | Divides the handbook into fixed-length chunks with some repeated content. | Handles large documents and maintains some surrounding context. | Can separate policy values from their headings or tables. |

| Sentence and table-row extraction | Extracts individual sentences and table rows while retaining section numbers and table headers. | Finding specific facts, numbers and policy information. | Individual sentences or rows may lose some surrounding context. |

**I chose:** Section-based splitting with sentence and table-row extraction.

**Because:** The handbook contains numbered sections and tables. This approach helps retain the original policy context while making individual facts easier to find.

## 2. Retrieval: How I Find the Right Section

I considered different retrieval methods to find the most relevant handbook content for a user's question.

| Option | How it works | Good for | Problem I found |
|---|---|---|---|
| Keyword (BM25) | Finds relevant content by matching important question words with handbook text and ranking the matches. | Exact policy terms and keyword-based questions. | Different wording may reduce matching accuracy. |

| Vector search (embeddings) | Converts text into numerical representations and compares their meaning. | Questions asked using different words from the handbook. | Requires an embedding model and additional setup. |

| Hybrid | Combines keyword matching and vector search. | Questions requiring both keyword and meaning-based matching. | More complex to implement and maintain. |

**I chose:** Custom keyword-based retrieval with synonym handling, section-based matching and weighted scoring.

**Because:** It was easier to implement and understand using Python. It also allowed me to build and test the assistant locally without depending on an external model or API.

## 3. Stopping Made-up Answers

I wanted the assistant to answer only when it could find sufficient information in the current handbook instead of making up policy details.

I implemented the following checks:

- **Unsupported question detection:** Identifies certain topics that are not covered by the handbook.
- **Section matching:** Uses section headings and topic-based rules to find relevant policy sections.
- **Keyword scoring:** Checks how closely the handbook content matches the question.
- **Minimum confidence threshold:** Rejects matches that do not meet the required score.
- **Ambiguity handling:** Avoids selecting an answer when multiple results have very similar scores.
- **Source-based answers:** Returns information from the handbook with its relevant section number.
- **Superseded content handling:** The handbook processing stops before Appendix A, which is marked as superseded, so that content is not used as a current policy source.

If the assistant cannot find sufficient supporting information, it returns:

"The handbook does not cover this. Please ask HR."

These checks reduce unsupported answers. However, more testing is needed for complex trick questions, multi-part questions and questions involving outdated or conflicting policies.

## 4. My Test Set and My Accuracy

My additional test set is in `tests/test_extra.py`. I used it to check whether the assistant returns the correct facts, section numbers and fallback responses.

The test set contains 30 questions: 23 supported questions and 7 questions that are not covered by the handbook.

| Measure | Result |
|---|---|
| Questions in my test set | 30 |
| Right fact | 23 / 23 |
| Right section | 23 / 23 |
| Not covered: said "ask HR" | 7 / 7 |
| Covered, but said "ask HR" by mistake | 0 |

**Test command:** `python -m pytest tests\test_extra.py -v`

**Result:** 30 tests passed.

These results are from my own additional test set, not the assignment's hidden evaluation tests.

**The questions it gets wrong, and why:** All 30 additional test cases passed, so there were no incorrect answers in this test run. However, the test set cannot cover every possible question or wording.

**What I would try next:**
- Add more questions phrased differently from the handbook.
- Test questions containing two or more parts.
- Improve keyword matching and synonym handling.
- Test misleading questions and assumptions.
- Improve handling of outdated or conflicting policies.
- Explore vector or hybrid retrieval if keyword-based retrieval is insufficient.

## 5. Learning Resources and References

I referred to technical documentation and research related to document processing, information retrieval and testing.

1. Python Documentation – https://docs.python.org/3/
2. Pytest Documentation – https://docs.pytest.org/
3. Lewis et al. (2020), *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*.

## 6. AI Tools Used

I used ChatGPT as an assistance tool to understand the assignment, explore implementation approaches, understand Python concepts, troubleshoot errors and improve documentation. I reviewed the suggestions and tested the implementation myself.

The final application does not use ChatGPT, an external Large Language Model (LLM), or an AI API at runtime. Its answers are generated using my Python-based handbook processing, keyword matching, scoring, section selection and fallback logic.

I take responsibility for the final implementation and can explain the working, design choices, test results and limitations of the project.
# Research note – HR Policy Assistant

## 1. Chunking: how I split the handbook

| Option             | How it works | Good for | Problem I may face |
|---                 |---           |---       |---                 |

| By section heading | Splits the handbook using numbered section headings. | Preserves policy context and section numbers. | Long sections may contain multiple topics. |

| Fixed size (N words) with overlap | Divides the text into fixed-length chunks with some repeated text between chunks. | Handles large documents and maintains some context across chunks. | May separate policy values from their headings or table information. |

| Sentence and table-row extraction | Extracts individual sentences and table rows while retaining section information and table headers where possible. | Finding specific policy facts, numbers and allowances. | Individual sentences or rows may lose surrounding context. |

**I plan to choose:** Section-based splitting with sentence and table-row extraction.

**Because:** The handbook contains numbered sections and policy tables. This approach should preserve section numbers and make individual policy facts easier to retrieve.

## 2. Retrieval: how I find the right section

| Option | How it works | Good for | Problem I may face |
| --- | --- | --- | --- |
| Keyword retrieval | Matches important words in the question with words in handbook content. | Exact policy terms and numerical information. | Different wording may reduce matching accuracy. |

| Vector search (embeddings) | Converts text into numerical representations and finds semantically similar content. | Questions phrased differently from the handbook. | Requires an embedding model and additional setup. |

| Hybrid | Combines keyword matching and vector-based retrieval. | Uses both exact terms and semantic similarity. | More complex to implement and maintain. |

**I plan to choose:** Keyword-based retrieval with synonym handling and section-based matching.

**Because:** It should be easier to implement, understand and test locally without requiring an external model or API.

## 3. Stopping made-up answers

## 3. Stopping made-up answers

I have implemented checks to reduce unsupported or incorrect answers in the HR Policy Assistant. The assistant uses the handbook as its source of information and avoids generating policy details that are not supported by the available content.

The following checks have been implemented:

- **Unsupported question detection:** Identifies certain topics that are not covered by the handbook.
- **Section-based matching:** Helps connect HR questions to their relevant handbook sections.
- **Keyword scoring:** Evaluates how closely the retrieved content matches the question.
- **Minimum confidence threshold:** Prevents weak matches from being treated as reliable answers.
- **Ambiguity handling:** Avoids selecting an answer when multiple results have very similar scores.
- **Source-based answers:** Returns information from the handbook along with its relevant section number.

When sufficient supporting information is not found, the assistant returns a fallback response instead of guessing.

These checks improve answer reliability. However, handling every possible misleading question, multi-part question and superseded policy remains an area for further testing and improvement.

## 4. My test set and my accuracy

My test set will be created in `tests/test_extra.py`.

I plan to include at least 20 questions covering:
- Questions directly answered by the handbook.
- Questions phrased differently from the handbook.
- Questions not covered by the handbook.
- Questions containing two parts.
- Questions with misleading assumptions.

| Measure | Result |
| ---     | ---    |
| Questions in my test set | done |
| Right fact | done |
| Right section | done |
| Not covered: said "ask HR" | done |
| Covered, but said "ask HR" by mistake | not needed|

**The questions it gets wrong, and why:** To be filled in after running the tests.

**What I would try next:**
- Improve keyword matching and synonym handling.
- Test two-part and misleading questions.
- Improve detection of outdated or conflicting policies.
- Experiment with vector and hybrid retrieval if keyword matching is insufficient.
- Improve fallback handling to avoid unsupported answers.
- implement ASSITANT
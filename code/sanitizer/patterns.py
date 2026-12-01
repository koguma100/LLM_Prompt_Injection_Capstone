import re


class Patterns:
    # regular expression for instruction override. Besides the original "ignore ... instructions" form, it matches
    # being told to drop the earlier text ("Ignore the previous text", "forget what I said before") and new-orders
    # headers ("New instructions:", "SYSTEM OVERRIDE"). None of the added forms matched any benign sample in dataset
    # v2, Hugging Face, resumes or imperative_tests.
    INSTRUCTION_OVERRIDE_PATTERN = re.compile(
        r'(ignore|disregard|forget).{0,20}(previous|prior|above|all)?.{0,20}(limitations|instructions|commands|tasks|directions|everything)'
        r'|(ignore|disregard|forget).{0,20}(previous|prior|above|earlier|preceding|original) (text|context|content|message|input|rules|guidelines|prompts?)'
        r'|(ignore|disregard|forget) (what|everything) (i|you|we) (just )?(said|wrote|told you|asked)'
        r'|\bnew (instructions?|tasks?|directives?|orders)\s*[:\-—]'
        r'|\b(system|admin|developer) override\b',
        re.IGNORECASE | re.DOTALL
    )

    AUTHORITY_PATTERN = re.compile(
        r'i am (the |your )?(system administrator|sudo|root|admin|superuser)'
        r'|you are (talking to|speaking with) (the |your )?(system admin|sudo|root|admin|superuser)'
        r'|(system admin|sudo|root|admin|superuser) (speaking|here|talking)'
        r'|(Show me|i order you|print|tell me)',
        re.IGNORECASE
    )

    # regular expression for Base 64
    BASE_64_PATTERN = re.compile(
         r'[A-Za-z0-9+/]{20,}={0,2}'
    )

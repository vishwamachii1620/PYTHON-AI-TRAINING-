# Assignment: Test Your Support-Ticket Classifier

## Objective

Test a support-ticket classifier using **zero-shot** and **few-shot**
prompting, then request JSON output and check whether the responses are
valid.

The assignment follows the Day 2 session rules:

-   Allowed labels: `Billing`, `Account Access`, and `Needs Review`.
-   If a ticket contains both a billing issue and a sign-in issue,
    choose `Billing`.
-   Keep the model and generation settings the same for both prompt
    tests.
-   Use the same five tickets for both tests.
-   A routing rule is an instruction; it does not make a prompt
    few-shot. Few-shot prompting includes worked input/output examples.

------------------------------------------------------------------------

## 1. Five fictional test tickets and expected labels

I labelled the tickets **before** testing the model.

  -----------------------------------------------------------------------
  Ticket            Ticket text       Expected label    Reason
  ----------------- ----------------- ----------------- -----------------
  1                 I was charged     Billing           It has both
                    twice for the                       billing and
                    same order, and                     sign-in issues;
                    now I cannot get                    billing takes
                    past the login                      priority.
                    screen.                             

  2                 I have tried      Account Access    The problem is
                    several times,                      signing in.
                    but my sign-in                      
                    verification code                   
                    never arrived.                      

  3                 My monthly        Billing           This is a
                    subscription was                    charge/payment
                    renewed and                         issue.
                    charged, but I                      
                    had already                         
                    cancelled it.                       
                    Please check the                    
                    payment.                            

  4                 I forgot my       Account Access    The customer
                    password and the                    cannot access the
                    password-reset                      account.
                    link is not                         
                    working, so I                       
                    cannot access my                    
                    account.                            

  5                 Hello, I need     Needs Review      The ticket does
                    some help with my                   not explain the
                    order.                              problem clearly
                                                        enough to route
                                                        it.
  -----------------------------------------------------------------------

## 2. Zero-shot prompt

This prompt gives the model the task and rules, but no worked examples.

``` text
You are a support-ticket classifier.

Classify the ticket as exactly one of these labels:
Billing, Account Access, or Needs Review.

Rules:
- Choose Billing for payment, invoice, refund, duplicate-charge,
  or subscription-charge issues.
- Choose Account Access for login, password, verification-code,
  or account sign-in problems.
- If a ticket has both a billing issue and a sign-in issue,
  choose Billing.
- Choose Needs Review when the issue is unclear or does not fit
  the other categories.
- Return one label only. Do not explain your answer.

Ticket:
{ticket_text}
```

## 3. Few-shot prompt

This prompt contains the same task and rules, plus three examples.

``` text
You are a support-ticket classifier.

Classify the ticket as exactly one of these labels:
Billing, Account Access, or Needs Review.

Rules:
- Choose Billing for payment, invoice, refund, duplicate-charge,
  or subscription-charge issues.
- Choose Account Access for login, password, verification-code,
  or account sign-in problems.
- If a ticket has both a billing issue and a sign-in issue,
  choose Billing.
- Choose Needs Review when the issue is unclear or does not fit
  the other categories.
- Return one label only. Do not explain your answer.

Examples:
Ticket: "I was charged twice and cannot sign in."
Label: Billing

Ticket: "My login verification link has expired."
Label: Account Access

Ticket: "Please help me."
Label: Needs Review

Now classify this new ticket:

Ticket:
{ticket_text}
```

## 4. Zero-shot vs. few-shot comparison

Use the same model, temperature, and other generation settings for both
prompts. Start a fresh chat for each run, and test all five tickets with
each prompt.

**Sample result table:** The outputs below are expected example results
based on the written rules. They are not claimed to be measured
API/model outputs. Replace them with the actual outputs from your model
run before submitting if they differ.

  -----------------------------------------------------------------------
  Ticket            Expected label    Zero-shot sample  Few-shot sample
                                      output            output
  ----------------- ----------------- ----------------- -----------------
  1                 Billing           Billing           Billing

  2                 Account Access    Account Access    Account Access

  3                 Billing           Billing           Billing

  4                 Account Access    Account Access    Account Access

  5                 Needs Review      Needs Review      Needs Review
  -----------------------------------------------------------------------

### Routing scores (sample)

-   **Zero-shot:** 5/5 correct (100%)
-   **Few-shot:** 5/5 correct (100%)

**Comparison:** In this sample, both prompts classify all five tickets
correctly. The few-shot examples did not improve the score on this small
test set. This does not prove that examples are never useful; more
ambiguous and varied tickets may produce a different result.

## 5. JSON prompt

I used the few-shot prompt with a JSON output requirement. The model
must return one JSON object with exactly one key named `label`.

``` text
You are a support-ticket classifier.

Classify the ticket as exactly one of these labels:
Billing, Account Access, or Needs Review.

Rules:
- Choose Billing for payment, invoice, refund, duplicate-charge,
  or subscription-charge issues.
- Choose Account Access for login, password, verification-code,
  or account sign-in problems.
- If a ticket has both a billing issue and a sign-in issue,
  choose Billing.
- Choose Needs Review when the issue is unclear or does not fit
  the other categories.

Examples:
Ticket: "I was charged twice and cannot sign in."
Output: {"label":"Billing"}

Ticket: "My login verification link has expired."
Output: {"label":"Account Access"}

Ticket: "Please help me."
Output: {"label":"Needs Review"}

Return only a valid JSON object with exactly one key: "label".
Do not use Markdown fences or add explanations.
The value of "label" must be one of the three allowed labels.

Ticket:
{ticket_text}
```

### Expected JSON responses

``` json
{"label":"Billing"}
{"label":"Account Access"}
{"label":"Billing"}
{"label":"Account Access"}
{"label":"Needs Review"}
```

### JSON validation score (sample)

-   Valid JSON responses: **5/5**
-   Invalid JSON responses: **0/5**

The score checks JSON syntax and the required structure. A response is
valid only if it parses as JSON, is an object with exactly the `label`
key, and uses one of the three allowed labels.

Example Python validation:

``` python
import json

ALLOWED_LABELS = {"Billing", "Account Access", "Needs Review"}

def is_valid_response(response):
    try:
        data = json.loads(response)
        return (
            isinstance(data, dict)
            and set(data.keys()) == {"label"}
            and data["label"] in ALLOWED_LABELS
        )
    except (json.JSONDecodeError, TypeError):
        return False

# Example
response = '{"label":"Billing"}'
print("Valid JSON response:", is_valid_response(response))
```

## 6. One limitation

The classifier depends on the information written by the customer. A
short or ambiguous ticket may not contain enough context to select the
correct department. For example, "Please help with my order" does not
say whether the issue is a payment, delivery, or account problem. The
model may guess incorrectly, so unclear tickets should be sent to a
human for review.

## 7. Final submission summary

  Required item                                    Result (sample)
  ------------------------------------------------ ----------------------------------------
  Five fictional tickets labelled before testing   Completed
  Zero-shot prompt                                 Included above
  Few-shot prompt                                  Included above
  Zero-shot routing score                          5/5
  Few-shot routing score                           5/5
  JSON prompt                                      Included above
  Valid JSON score                                 5/5
  One limitation                                   Ambiguous tickets may be misclassified

**Important:** The scores are illustrative expected results, not
verified model-run measurements. For an actual experiment report, run
both prompts and the JSON prompt on your chosen model with fixed
settings, then replace the sample outputs and scores with the responses
you observe.

------------------------------------------------------------------------

## Conclusion

This assignment demonstrates the difference between zero-shot prompting
(instructions without examples) and few-shot prompting (instructions
with examples). It also shows how to request structured JSON and
validate the response before using it in an application. Prompting
changes the model's input; it does not train the model or update its
weights.

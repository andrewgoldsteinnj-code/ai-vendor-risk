# Before you request an AI tool: one page for business owners

You found an AI tool your team wants. Security and legal will run the full questionnaire, but these ten questions decide most reviews. Ask the vendor before you file the request, and attach their answers. "Yes" is the answer you want each time.

| # | Ask the vendor | Why it matters | Full question |
|---|---|---|---|
| 1 | Is training on our data off by default, and is that in the contract? | Otherwise what your team types can end up in someone else's model. | D1 (hard stop) |
| 2 | Is our data kept separate from other customers' data? | A shared store can show your data to another company. | S4 (hard stop) |
| 3 | Will you tell us about an incident within a set time, by contract, with a named contact? | Without it, you may learn about a breach from the news. | L3 (hard stop) |
| 4 | Can you list every action the AI takes on its own, like sending email or moving money? | Actions, not answers, cause the worst incidents. | T1 |
| 5 | Can we turn off actions we don't need, and require a person to approve the risky ones? | One agent sent $96,000 to the wrong bank because nobody had to approve. (ai-incident-tabletop, scenario 4) | T2 (hard stop), T3 |
| 6 | Do you log every action the AI takes, with who, what and when? | Without logs, nobody can say what happened. | L1 (hard stop) |
| 7 | Can we turn the AI off ourselves, right away? | Waiting on a vendor ticket during an incident costs hours. | L5 |
| 8 | Will you tell us before you add or change AI features? | A feature turned on by default leaked employee data in scenario 2. | G5 |
| 9 | How long do you keep our prompts and files, and can we shorten it? | The less is kept, the less can leak. | D2 |
| 10 | Can we get all our data out, and is it deleted when we leave? | So you aren't locked in, and nothing is left behind. | X1, X2 |

## What happens next
1. Security scores the vendor with the full questionnaire (34 questions).
2. Low tier: approved with standard terms.
3. Medium tier: approved with conditions, such as settings to change or contract terms to add. See the [Clearpath example](../examples/clearpath-report.md).
4. High tier, or any hard stop not fully met: not approved until it's fixed, or a written risk acceptance is signed by you as the business owner. See the [Scout example](../examples/scout-report.md).

If the tool won't take actions on its own, questions 4 to 6 may not apply. Say so in the request.

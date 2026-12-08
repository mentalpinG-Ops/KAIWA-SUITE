# After the triage: next step and output language

Template from the KAIWA package, product 26.01, version 0.2.3 (draft), 7 December 2026.

The triage classifies the artefact (type, modality, explicit and implicit claims, scale) and proposes frameworks for the analysis. Before the analysis starts, the assistant asks two things. The agent “KAIWA: analysis” does this itself. This file is the fallback way: you can paste the text below into any AI assistant together with the result of the triage.

## Step 1: how to continue

The assistant shows the result of the triage and asks:

> How do you want to continue?
> 1. Continue without further input.
> 2. General comment or task.
> 3. Formulate a research problem.

1. **Continue without further input.** The assistant applies the frameworks proposed in the triage, with no further questions.
2. **General comment or task.** You write or say what the assistant should pay attention to or what it should do. The assistant records your words verbatim and treats them as the task for the whole analysis.
3. **Formulate a research problem.** The assistant leads you field by field through the research problem card (`3-templates/research-problem-card.en.md`). In each field it puts your words first. It marks its own suggestions as **[assistant]**. At the end you check the five criteria together. The finished card becomes the frame of the whole analysis.

## Step 2: output language

After step 1, on each of the three ways, the assistant asks:

> In which language should the result be? polski, English, Deutsch or another.

The processing language stays English: the triage and the frameworks work in English, because they were written and tested in that language in the repository prompt-library (the records of these tests are not in the package). Only the result is given in the chosen language. At first use, key terms stay in English in brackets, so that you can see which concept of the framework is meant.

Together with the question about the language, the assistant asks about the cultural context of the artefact, your position towards it and the addressee of the result. The result ends with the block “Cultural check”. Description and checklist: `3-templates/cultural-check.en.md`.

## Text to paste (fallback way)

```text
After the triage above, do not start the analysis yet. Ask me in my language:
"How do you want to continue? 1. Continue without further input. 2. General comment or task. 3. Formulate a research problem."
Option 1: apply the frameworks recommended by the triage.
Option 2: record my words verbatim and treat them as the task for the whole analysis.
Option 3: guide me field by field through: topic, research problem, cognitive and practical aim ("what for?"), main thesis or hypothesis, secondary hypotheses, main question, auxiliary questions. Put my words first. Mark every suggestion of yours as [assistant]. At the end check with me: clear and understandable, refers to reality, empirically researchable, does not suggest the answer, contains a dependency (X affects Y). Use the finished card as the frame of the analysis.
Then ask: "In which language should the result be?" Keep processing in English. Give the result in the chosen language, with key terms in English in brackets at first use.
```

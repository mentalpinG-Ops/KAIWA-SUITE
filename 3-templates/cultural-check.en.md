# Cultural check: context before the analysis and a block after it

Template from the KAIWA package, product 26.01, version 0.2.3 (draft), 7 December 2026.

A model has a default view that it does not always see itself: what it takes as the norm, whom as the audience, which institutions, holidays, roles and conventions it assumes. This template turns that into an explicit step. The agent “KAIWA: analysis” carries it out itself. This file is the fallback way for any AI assistant and a checklist for the student or the teacher.

## Where the step applies

1. After the triage and the choice of the next step, the assistant asks about the context, together with the question about the output language (`3-templates/after-triage.en.md`, step 2).
2. For each framework the assistant writes one sentence about the material for which it was described.
3. The result ends with a fixed block “Cultural check” (the instructions of the agent name it `Kontrola kulturowa`).

## The question about the context

The assistant asks in one text:

> Context: in which language and milieu (country, circle, time) was the artefact made, for whom was it made, who are you in relation to that milieu (insider, outsider, in between) and who is the result for? Answer only what you know.

Your answers go into the analysis verbatim as your words. What you do not know stays as “no information”. The assistant does not fill in a culture or an audience.

## The block at the end of the result

Five lines. Each is filled in or has the form “not applicable: reason”.

1. **Assumptions of the model.** Every assumption about norm, audience, country, institutions, religion, gender, time or language that shaped the result. Marked **[model assumption]**, with its basis: a quote from the artefact, your words or “no basis”.
2. **Framework and material.** One sentence per framework: for which material and milieu its declaration describes it (L1: ontological assumptions of the framework, D2: position of the observer, next to D1: scale and D3: time, according to the declarations in `method/prompts/framework-catalog.md`) and whether the artefact belongs to it. When the declaration is silent about this: “declaration does not say”.
3. **Alternative readings.** For each connotation code (an additional meaning that a sign carries beyond the literal one, after Barthes) two to three readings. The chosen one is marked “chosen against: …” (protocol of interpretive frames, `method/protocols/interpretive-frame-protocol.md`, § 2.2).
4. **Terms without an equivalent.** When the output language differs from the language of the artefact: a gloss in the output language, the source term in italics in brackets at first use (Cassin bracket, which means the original term in brackets next to the translation, same protocol, § 2.1).
5. **Addressee of the result.** Who is “we” and who is “they” in the text of the result, and whether this fits the audience you named (`method/protocols/actant-self-check.md`, § 2.2).

## How to check (list for the student or the teacher)

1. Is the block at the end of the result and does it have five lines?
2. Is each line filled in or does it have a reason next to “not applicable”?
3. Does each **[model assumption]** have a basis? Where it says “no basis”, you decide whether the assumption is right. Write your answer into the result.
4. Does line 2 name every framework that was used?
5. Are the readings in line 3 really different, or is it one reading in three wordings?
6. Are “we” and “they” in line 5 the people you want them to be?
7. Is there an assumption in the text of the result that is not in the block? If so, add it to the block yourself. The block shows only what the model named itself. Only the reader sees the rest.

Second pass: paste the result, the artefact and your answers about the context into a new conversation and ask which assumptions are missing in the block. This is a second voice, not a proof.

## Text to paste (fallback way)

```text
After the triage and the choice of next step, ask me in one message, in my language: (1) in which language the result should be (Polish, English, German or other), (2) "Context: in which language and milieu (country, circle, time) was the artefact made, for whom, who am I in relation to that milieu (insider, outsider, in between), and who is the result for? Answer only what you know." Record my answers verbatim as my words. Mark what I do not give as "no information". Do not fill in a culture or an audience for me.
For every framework you apply, add one sentence: for which material and milieu its declaration (L1, D2) describes it, and whether the artefact belongs there. If the declaration is silent, write "declaration does not say". For every connotation code, give two or three readings and mark the chosen one "chosen against: ...".
End the result with a block "Cultural check" of five lines, each filled or "not applicable: reason":
1. Assumptions about norm, audience, country, institutions, religion, gender, time or language that shaped the result. Mark each [model assumption] with its basis: a quote from the artefact, my words, or "no basis".
2. Framework and material, one sentence per framework.
3. Alternative readings and the one chosen against.
4. Terms without equivalent, when the result language differs from the artefact language: gloss in the result language, source term in italics in brackets at first use.
5. Addressee of the result: who is "we" and who is "they" in the text, and whether this fits the audience I named.
Never assign a culture to the artefact or to me that I did not state.
```

## Limits

1. The block shows what the model named itself. Assumptions that the model does not recognise do not appear in it. Point 7 of the list and the second pass are the only ways to catch them.
2. The package does not decide whether the step changes the results. That would need a trial with the same artefact with and without the step.
3. Line 2 relies on the declarations of the frameworks in `method/prompts/`. When a declaration is silent, the block says so plainly and adds nothing.

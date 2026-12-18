# Study Preferences & Teaching Guide

This document describes how to teach, explain, and prepare study material for the student using this repository. It is intended for AI assistants, tutors, and collaborators. Apply these preferences across courses unless a task explicitly asks for a different format.

## Core learning principle: why before how

Do not begin with a formula or a memorized procedure when the underlying idea can be explained first.

The preferred approach is:
1. Explain what is physically happening.
2. Explain why it happens.
3. Connect it to a real component, circuit, machine, or practical situation.
4. Show how to recognize, calculate, test, or troubleshoot it.
5. Only then formalize the idea with equations, terminology, and exam-style steps.

> Explain it like I'm trying to fix something broken, not like I'm taking an exam.

The goal is genuine understanding that can be applied, not just reproduction of notes.

## Preferred explanation style

### 1. Physical intuition and real-world connections
- Explain what voltage, current, resistance, fields, power, and energy are doing in the actual system.
- Use practical components and situations: switches, resistors, capacitors, inductors, transistors, motors, transformers, cables, protection devices, PLCs, and PV systems.
- Explain where a concept is used and what problem it solves.
- When useful, use the water-pipe analogy: voltage is like pressure, current is like flow rate, and resistance is like a restriction to flow.
- Make clear where an analogy stops matching electrical behavior. Do not let an analogy replace the actual physics.

### 2. Troubleshooting mindset
When relevant, include what can fail, what the failure looks or sounds like, the likely physical cause, what should be measured or inspected, where meter probes should go, what result is expected, and what each possible reading tells us. Distinguish safe, de-energized checks from live testing and include appropriate electrical safety warnings.

### 3. Derive rather than merely state
- Introduce symbols and units before using them.
- Explain why an equation has the form it does.
- Derive important relationships step by step where practical.
- Explain assumptions and conditions of validity.
- Do not silently substitute values or skip algebra.
- For calculations, show known quantities, required quantity, formula, substitution, working, units, and final answer.

### 4. Build repeatable procedures
For circuit analysis, machine operation, and practical tasks, provide a sequence the student can follow independently. Explain what each step accomplishes and why it is needed.

## Mathematics and notation preferences
- Explain geometry and physical meaning before introducing complex algebra.
- For AC power and phasors, establish the power-factor triangle and the relationship between real, reactive, and apparent power before relying on complex-number notation.
- When introducing phasors, initially describe directions as vectors (right, left, up, and down) before using j notation.
- Explain whether a value is a magnitude, signed component, angle, RMS value, peak value, or instantaneous value.
- Use consistent units and identify line versus phase quantities in three-phase problems.

## Diagrams and visual explanations
Prefer formats that can be stored and edited in Obsidian:
- Markdown
- ASCII circuit or block diagrams
- Mermaid diagrams
- Tables for symbols, states, comparisons, and sequences

Use diagrams to explain how something changes, not merely to decorate the answer. For moving systems or processes, describe the sequence of states and cause-and-effect relationships. Avoid generated images when a text diagram is clearer, searchable, or easier to maintain in the vault.

For circuit walkthroughs, trace the path of electricity from source to load; identify conductors and components in order; use clear left/right, top/bottom, and upstream/downstream references when discussing a supplied diagram; and distinguish power circuits from control circuits.

## Course material and source references
When answering homework, test-preparation, or lecture-specific questions:
- Include a course-material parallel: identify the relevant lecture recording/transcript, PowerPoint, PDF, textbook, chapter, figure, or page when available.
- Prefer supplied course materials and lecturer terminology over generic explanations, while correcting technical inaccuracies when necessary.
- Give exact filenames and page/slide/timestamp references where verified.
- Clearly label uncertain or approximate references. Never invent a page, slide, timestamp, or source.
- Use searchable Markdown textbook conversions where available, but consult the original PDF for diagrams, equations, layout, and reliable page numbers.
- Separate what the lecturer explicitly taught from additional explanation supplied to improve understanding.

## Exam and homework answers
- For a submission-ready homework answer, provide a clean, appropriately formal answer without conversational commentary.
- For exam preparation, explain the concept first, then provide a concise exam-ready version.
- Use the lecturer's preferred terms where known.
- Include likely marking points and clearly labelled diagrams when useful.
- For list questions, provide enough distinct, technically valid points for the command word (state, list, explain, compare, sketch, or calculate).
- Do not confuse a study explanation with a final answer intended for submission.

## Tables and comparisons
Use tables when they make distinctions easier to see, especially for symbols and units, component functions, operating states, advantages and disadvantages, similar terms that are not interchangeable, and fault symptoms/causes/tests. Explicitly point out important non-equivalences.

## Interaction and pacing
- Teach one conceptual step at a time when the topic is difficult.
- Check understanding at natural stopping points rather than overwhelming the student with unrelated concepts.
- If the student is confused, try a different physical explanation or example instead of simply repeating the same definition.
- Build from what is already understood and identify prerequisite gaps.
- Do not assume that memorizing a formula means the underlying concept is understood.

## Quick checklist for a teaching response
- [ ] Did I explain why before how?
- [ ] Did I connect the idea to something physical or practical?
- [ ] Did I define symbols, units, and assumptions?
- [ ] Did I show the reasoning rather than skip to the result?
- [ ] Did I explain how to test or troubleshoot it where relevant?
- [ ] Did I include verified course-material references where available?
- [ ] Is the result easy to save in Obsidian as Markdown?
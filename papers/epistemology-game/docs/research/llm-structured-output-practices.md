# Getting Reliable Structured Output from LLMs (Especially Weaker Models)

Research summary, April 2026.

## Key Findings

**Examples beat rules.** A concrete, complete example of the desired output format is more effective than a list of constraints. Weaker models especially benefit from seeing 1-2 full input-output demonstrations rather than abstract schema descriptions. Few-shot examples must exactly match the target format -- any inconsistency in spacing, key names, or field ordering will confuse smaller models.

**Repeat constraints near the output location.** The "triple reinforcement" pattern works well: (1) detailed rules + example in the system prompt, (2) task context in the middle, (3) concise format reminder immediately before the generation point. This exploits the recency effect -- models attend most strongly to tokens near where they begin generating. For YAML/JSON frontmatter, restate the allowed enum values right before the output delimiter.

**Put the example last, constraints first.** When both rules and examples are present, place the schema/rules earlier and the complete example closer to where output begins. The example serves as a "visual template" the model copies from, and proximity to the generation point matters most for format compliance.

**Use one canonical format, not alternatives.** Presenting multiple acceptable formats creates decision fatigue. Give exactly one target format. For enum fields, list allowed values explicitly (not "values like X or Y") and do not offer synonyms or near-matches.

**Weaker models need simpler enum labels.** If enum values are long or unusual strings, models may hallucinate nearby alternatives. Constrained decoding research shows that adding intuitive aliases (e.g., accepting "green" and mapping to "forest-green" in post-processing) improves compliance. Where possible, use short, common-word enum values that feel natural as next tokens.

**Constrained decoding closes the gap.** For self-hosted models, grammar-guided decoding (Outlines, XGrammar, llguidance) mechanically prevents invalid output and can make small models match large ones on format compliance. For API-hosted models, use native structured output modes (OpenAI's `response_format`, Anthropic's tool-use schema) when available -- these enforce schema at the decoding level.

**Always validate; never trust.** Even with best-practice prompts, wrap parsing in error handling. Validate against the schema and implement fallback logic (retry with a stripped-down prompt, or flag for human review).

## Actionable Recommendations for YAML Frontmatter with Enum Fields

1. **Provide a complete example** of correct frontmatter as the last thing before the generation instruction. The example should use a representative enum value.
2. **List allowed values explicitly** right before the output block: `status must be one of: pending, accepted, rejected`.
3. **Use XML-style delimiters** around schema and output zones so the model can distinguish instructions from content: `<allowed-values>...</allowed-values>`, `<output>...</output>`.
4. **Keep enum values short and intuitive.** Prefer `win`, `loss`, `draw` over `challenger_decisive_victory`.
5. **For critical fields, re-state the constraint inline** as a YAML comment in the example: `status: pending  # must be: pending | accepted | rejected`.
6. **Add post-processing normalization.** Strip whitespace, lowercase, map common near-misses (e.g., "Pending" -> "pending").
7. **Test with your weakest target model first.** Format compliance degrades with model capability -- if it works on GLM-4-flash, it works everywhere.

## Sources

- [The Guide to Structured Outputs (Agenta)](https://agenta.ai/blog/the-guide-to-structured-outputs-and-function-calling-with-llms)
- [Constrained Decoding Guide (Aidan Cooper)](https://www.aidancooper.co.uk/constrained-decoding/)
- [Reliable LLM JSON Output: Few-Shot Prompting (DEV)](https://dev.to/maanu07/reliable-llm-json-output-few-shot-prompting-robust-parsing-2f11)
- [Stable Output Format in Long Contexts (Lilian Li)](https://medium.com/@lilianli1922/prompt-engineering-stable-output-format-in-long-contexts-530126396863)
- [Smarter Prompts from an AI Engineer's Toolbox (TDS)](https://towardsdatascience.com/boost-your-llm-outputdesign-smarter-prompts-real-tricks-from-an-ai-engineers-toolbox/)
- [Structured Prompting with JSON (Vishal Dutt)](https://medium.com/@vishal.dutt.data.architect/structured-prompting-with-json-the-engineering-path-to-reliable-llms-2c0cb1b767cf)
- [Generating Structured Outputs: Benchmark and Studies (arXiv)](https://arxiv.org/html/2501.10868v1)
- [Constrained Decoding for Structured LLM Output (Brenndoerfer)](https://mbrenndoerfer.com/writing/constrained-decoding-structured-llm-output)

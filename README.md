# Clinical Note Generator (SOAP/DAP/Progress Notes)

![LangChain](https://img.shields.io/badge/LangChain-0.2-green)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama3-purple)

LLM-powered clinical documentation assistant that generates structured SOAP, DAP, and Progress Notes from structured mental health intake data. Designed to reduce administrative burden while maintaining documentation standards.

## Note Formats

| Format | Sections | Use Case |
|---|---|---|
| SOAP | Subjective, Objective, Assessment, Plan | Most common clinical format |
| DAP | Data, Assessment, Plan | Streamlined alternative |
| Progress Note | Brief narrative | Between-session updates |

## Example Input

```json
{"presenting_problem": "Low mood, 3 weeks", "phq9_score": 14, "risk_level": "low"}
```

## Disclaimer

Generated notes require **mandatory clinician review** before use. This tool assists documentation, not replaces clinical judgment. All notes should be verified for accuracy, appropriateness, and compliance with local standards.

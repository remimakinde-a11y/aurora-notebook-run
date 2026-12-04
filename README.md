# AuroraStay Q&A

Policy-grounded answers for the attached AuroraStay guest-service documents.

## Run

```powershell
python aurora_qna.py test.csv test_answers.csv
python aurora_qna.py evaluation.csv evaluation_answers.csv
```

The answer generator returns a concise guest-facing response plus a policy context reference. It does not invent property details that are absent from the supplied policy documents.

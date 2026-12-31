# Find evidence-backed answers in local text

Python 3.12, standard library only. No API keys or network access required.

Run tests from this directory with `python3 test_app.py`. Run `python3 app.py --help` for arguments.

This is a local implementation. Review inputs and results before operational use.

For a local browser interface, run `python3 ui.py` and open http://127.0.0.1:7860. The interface binds to localhost.

## How it works

Retrieve evidence from local documents. The local implementation supports rank matching sentences and return source quotes.

### Functional flow

```mermaid
flowchart TD
  I["Question and named documents"] --> P["Token overlap ranking"]
  P --> O["Source excerpts"]
```

### Technical architecture

```mermaid
flowchart TD
  Q["Question"] --> R["Token overlap ranker"]
  D["Named local documents"] --> S["Sentence splitting"]
  S --> R
  R --> E["Source and quote pairs"]
```

| Component | Responsibility |
| --- | --- |
| Browser or CLI | Accept input and show results |
| Retrieval engine | Process the input |
| Local documents | Supply data or provide local storage |
| No external model required | Runtime boundary or constraint |

## Quick start

From local-app, run

```sh
python3 ui.py
# CLI
python3 app.py "Where is the office?" memo.txt
```

Open http://127.0.0.1:7860 in your browser.

## Verification

Run `python3 test_app.py` from `local-app`.

## Limitations

The system retrieves matching sentences. It cannot guarantee factual correctness or detect every unsupported claim.

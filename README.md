# Cons_free_AI

Retrieve evidence from local documents. See the [local implementation guide](local-app/README.md).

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

## Original project notes

# Cons_free_AI

A keyless local implementation is available in [local-app](local-app/README.md).

Run `cd local-app && python3 ui.py`, then open http://127.0.0.1:7860.

See the local guide for tests and limitations.

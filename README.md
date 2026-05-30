# Dynamic State String Mutation Guessing Engine

An interactive command-line Hangman-style word guessing algorithm engineered utilizing parallel tracking array architectures and structural validation rules.

## 🛠️ Engineering Concepts Applied
* **Parallel State Tracking Arrays:** Leverages twin mutable string lists (`word` and `guessed`) to synchronously mask target characters and track live state updates.
* **Linear Array Mutation & Masking:** Destructively replaces guessed indexes with blank spatial masks (`_`) to guarantee that duplicate letter checks systematically process consecutive character occurrences.
* **Persistent Runtime Control Loop:** Drives execution stability through an infinite conditional loop structure with hardcoded break conditions upon complete array resolution.

## Instructions
Run the guessing engine application from your local terminal session:
```bash
python main.py

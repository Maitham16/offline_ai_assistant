# An offline AI assistant for your notes

Ask a question about your notes and check the answer against the original file. In this Kilizu tutorial, Python finds a passage and Ollama runs Qwen3 on your computer.

1. [Local-Notes-Starter.zip](https://github.com/Maitham16/offline_ai_assistant/releases/download/v1.0.0/Local-Notes-Starter.zip) — follow along from an empty `ask.py` with six sample notes.
2. [Local-Notes-Complete.zip](https://github.com/Maitham16/offline_ai_assistant/releases/download/v1.0.0/Local-Notes-Complete.zip) — run the finished assistant or compare your work with six checkpoints.

[View the project on GitHub](https://github.com/Maitham16/offline_ai_assistant)

## 1. Open the project

Download one ZIP. On Windows, right-click the ZIP and choose **Extract All**. On macOS, double-click it. In [VS Code](https://code.visualstudio.com/), choose **File → Open Folder**. Open the folder where you can see these three items together.

- `ask.py` is the program you will build or run.
- `notes` contains six fictional Markdown files. Markdown is plain text with simple formatting.
- `requirements.txt` lists the two Python packages used by the program.

If you see another folder with the same name, go one level deeper. Choose **Terminal → New Terminal** in VS Code. The terminal should start inside the folder that contains `ask.py`.

## 2. Install the tools

You need an internet connection for setup. Install [Python](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download), then open Ollama. Python 3.13 is a good choice for this tutorial. Reopen VS Code if you installed either tool while it was open.

Run these commands one at a time. The model download is about 1.4 GB. The computer also needs memory to run it.

```text
ollama --version
ollama pull qwen3:1.7b
ollama list
```

Check that `qwen3:1.7b` appears in the list. You only need to download the model once. The ZIP does not include it.

## 3. Set up Python

A virtual environment keeps this project's packages together in a folder named `.venv`. Pick the commands for your system.

### Windows · Command Prompt

Use the menu beside **+** in the terminal panel to open **Command Prompt**. Run each line separately.

```bat
py --version
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

If `py` is unavailable and `python --version` shows Python 3, use `python` for the first two commands too.

### macOS · Terminal

```sh
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

You can also install with `.venv/bin/python -m pip install -r requirements.txt` from the project folder. This selects the same environment directly.

## 4. Ask a question

If you chose the starter, the file is deliberately empty. Type the code with the lesson, then save. Running an empty file prints nothing. The complete download works immediately after setup.

On Windows, run `python ask.py`. On macOS, run `python3 ask.py`. If you open a new terminal later, repeat the activation line from step 3 before running the program.

At the `Ask >` prompt, type this question and press Enter.

```text
How did we fix the preview port conflict?
```

The answer should mention a change from port 8000 to 8080. Look for `notes/fixes.md:3-7`. That means lines 3 through 7 in the file. Type `y` and press Enter to read the passage, or press Enter to finish. Python supplies the filename and line numbers. Check the original words whenever accuracy matters.

Run the program again for each new question. After the first answer, try `ollama ps` to see where the model is running. It may disappear from that list after a period of inactivity.

## 5. Try three experiments

- **Break a tie.** Ask “How did we fix the preview port?” Two passages score two points each. Add “conflict” before the question mark and run again. Now one passage has three points.
- **Test a change.** In `notes/fixes.md`, replace `8080` with `5050`, save and repeat the original question. Check that the answer follows the edit. Change it back for the next run.
- **Leave the answer out.** Ask “What time does the train leave?” You should see `No clear match. Try more specific words.` Python skips the model call when the search has no clear winner.

## Compare your code

The complete download and the GitHub project include six small programs. Run each from the project folder. For example, use `python checkpoints/01.py` on Windows or `python3 checkpoints/01.py` on macOS.

| File | What to check |
| --- | --- |
| `01.py` | Python lists six Markdown filenames. |
| `02.py` | The contents of the preview log appear in the terminal. |
| `03.py` | The same error occurs in three files. |
| `04.py` | The question gives three distinct search terms. |
| `05.py` | The meeting note splits into two sections with line numbers. |
| `06.py` | The three matching sections score 2, 3 and 1. Remove “conflict” from the question to get 2, 2 and 1. |

## How the search works

Use short English notes saved as UTF-8 `.md` files directly inside `notes`. Start each topic with `## ` followed by a heading. Python skips the top-level title beginning with `# ` and ignores blank lines. It compares unique sequences of English letters and digits that are at least four characters long. Matching ignores capitalization. Repeating “port” five times still gives one point for that word.

The top section must have at least two matching terms and beat every other section. A keyword match can miss synonyms or select an unrelated passage. The model can also make mistakes. Check the source text before relying on an answer.

## Keep your files local

After setup, this example works offline with no API key or per-question fee. It sends the question and one matching section to Ollama at `127.0.0.1:11434` on the same computer. It does not need a cloud model. Work in a local folder outside cloud sync if you want to keep private files on one device. Use copies of notes you trust. Keep personal notes and edits to sample files out of public repositories.

## If you get stuck

- **No files appear.** Check the folder you opened. On Windows use `dir`, or use `ls` on macOS. You should see `ask.py`, `requirements.txt` and `notes`.
- **Python cannot import ollama or rich.** Activate the environment again and repeat the package installation in step 3.
- **The assistant asks you to open Ollama.** Start the Ollama app. Retry `ollama list` and check for the exact model name. If it is missing, repeat the download in step 2.
- **The first answer takes a while.** Ollama needs to load the model. Time and memory use depend on your computer.

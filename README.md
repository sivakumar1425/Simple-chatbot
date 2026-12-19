# Simple Python Chatbot

A rule-based, text-based Python chatbot for the AI/ML Project 01 assignment. It greets the user by name and responds to supported messages until the user exits.

## Objectives and features
- Practice input/output, functions, if/elif/else and while loops.
- Case-insensitive greetings, name questions, thanks, help and goodbye.
- Handle blank and unsupported messages.
- No third-party dependencies.

## Setup (Windows, Command Prompt)
```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python chatbot.py
```

On macOS/Linux, activate with `source venv/bin/activate`.

## Example (Sivakumar)
Enter a name, then try `Hi`, `What is your name?`, `Thanks`, `help`, and `exit`.
The program also accepts `bye`, `goodbye` and `quit` to exit.

## Output
The following image is a rendered transcript of a real test run (not an OS screenshot).

![Test run](screenshots/output.png)

## Testing
Tested greeting, name question, thanks, unknown input, blank input and exit. Try uppercase variants such as `HI` as well.

## Repository
Publish this folder as a public GitHub repository named `Simple-Python-Chatbot`. Add your repository URL here after publishing.

# Voice Assistant

A desktop voice assistant in Python. It listens once, transcribes with Google's speech API, and dispatches the command to an action — time, date, opening sites, or a Google search.

This was my first assistant project: a single-turn listen → parse → act loop, before I knew anything about intent classification.

**[Project page →](https://syeda-duaa.github.io/tools/voice-assistant/)**

---

## Commands it understands

Say one of these after the greeting:

| You say | It does |
|---|---|
| "What is my name" | Speaks your configured name |
| "What is the time" | Current time, 12-hour |
| "What is today's date" | Full date, e.g. *Thursday, December 04, 2026* |
| "Open Google" | Opens google.com |
| "Open YouTube" | Opens youtube.com |
| "Search for *query*" | Google search for the rest of the sentence |
| "Open Notepad" | Launches Notepad |
| "Stop" / "Exit" | Quits |

## How it works

```
microphone ──► SpeechRecognition ──► recognize_google() ──► lowercase string
                                                                    │
                                          keyword matching ─────────┤
                                                                    ▼
                                             pyttsx3 speaks + webbrowser acts
```

The dispatch is a chain of `if "phrase" in command` checks, evaluated top to bottom. It is not a classifier and it does not handle paraphrasing: "what's the time" works because it contains "time", but "do you know what hour it is" does not.

**Known limitation, deliberately left visible:** an `else` branch answers *"Sorry, I didn't understand that"* rather than guessing. Given this is keyword matching, guessing would be wrong more often than admitting ignorance.

Error handling covers the two failure modes that actually occur: `UnknownValueError` when the microphone picks up something that isn't speech, and `RequestError` when the recognition API is unreachable. Both speak a message instead of raising a traceback.

## Run it

```bash
git clone https://github.com/syeda-duaa/voice-assistant-in-python.git
cd voice-assistant-in-python
pip install -r requirements.txt
python voice_assistant.py
```

**`pyaudio` is the usual stumbling block.** It compiles against PortAudio:

| OS | Fix |
|---|---|
| Windows | `pip install pipwin && pipwin install pyaudio` |
| macOS | `brew install portaudio && pip install pyaudio` |
| Debian / Ubuntu | `sudo apt install portaudio19-dev python3-dev && pip install pyaudio` |

A working microphone is required — speech recognition uses `sr.Microphone()`.

**Platform note:** the "Open Notepad" command calls `notepad.exe` and is Windows-only. Everything else is cross-platform.

## Configuration

The name it will say back to you lives at the top of the file:

```python
user_name = "Dua"
```

## Notes

- **Single-turn by design.** The script listens once and exits its main block; it is not a continuous wake-word listener. Adding a `while True` wrapper is the obvious next step.
- **Recognition is cloud-based.** `recognize_google()` sends audio to Google's API and needs an internet connection. Fully offline recognition would mean swapping in Vosk or Whisper.
- **TTS is local.** `pyttsx3` uses the OS speech engine (SAPI5, NSSpeechSynthesizer, or espeak), so the voice differs by platform.

## Structure

```
voice-assistant-in-python/
├── README.md
├── requirements.txt
└── voice_assistant.py     # recognizer, TTS engine, command dispatch
```

## Stack

`Python` · `SpeechRecognition` · `pyttsx3` · `webbrowser`

## Author

[Syeda Dua Bukhari](https://github.com/syeda-duaa) — [portfolio](https://syeda-duaa.github.io) · [LinkedIn](https://www.linkedin.com/in/syeda-duaa-bukhari-783911352/)

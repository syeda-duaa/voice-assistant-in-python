# Voice Assistant

A desktop voice assistant in Python. It listens once, transcribes with Google's speech API, and dispatches the command to an action — time, date, opening sites, or a Google search.

This was my first assistant project: a single-turn listen → parse → act loop, before I knew anything about intent classification.

<p>
  <a href="https://syeda-duaa.github.io/tools/voice-assistant/"><img alt="Write-up" src="https://img.shields.io/badge/write--up-read%20it-0f766e?style=flat-square"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="SpeechRecognition" src="https://img.shields.io/badge/SpeechRecognition-3.10-4B8BBE?style=flat-square">
  <img alt="pyttsx3" src="https://img.shields.io/badge/TTS-pyttsx3-6A5ACD?style=flat-square">
  <a href="https://github.com/syeda-duaa/voice-assistant-in-python/blob/main/LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green?style=flat-square"></a>
</p>

## Commands it understands

```mermaid
flowchart TD
  M[Microphone] --> R[sr.Recognizer.listen]
  R --> G[recognize_google<br/>cloud, needs network]
  G --> L[lowercase the transcript]
  L --> K{keyword match}
  K -->|time| T[datetime.now]
  K -->|open google| W[webbrowser.open]
  K -->|search for X| S[Google query URL]
  K -->|open notepad| N[notepad.exe]
  K -->|stop| Q[exit]
  K -->|no match| U[Did not understand]
  T --> V[pyttsx3 speaks<br/>local OS engine]
  W --> V
  S --> V
  N --> V
  Q --> V
  U --> V
  G -->|UnknownValueError| V
  G -->|RequestError| V

  style K fill:#0f766e,color:#fff
```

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

The dispatch is a chain of `if "phrase" in command` checks, evaluated top to bottom. It is not a classifier and it does not handle paraphrasing: "what's the time" works because it contains "time", but "do you know what hour it is" does not.

**Known limitation, deliberately left visible:** an `else` branch answers *"Sorry, I didn't understand that"* rather than guessing. Given this is keyword matching, guessing would be wrong more often than admitting ignorance.

Error handling covers the two failure modes that actually occur: `UnknownValueError` when the microphone picks up something that isn't speech, and `RequestError` when the recognition API is unreachable. Both speak a message instead of raising a traceback.

**One asymmetry worth knowing:** `pyttsx3` runs locally through the OS speech engine, so it works offline — but `recognize_google` posts audio to Google and needs a connection. Half of this assistant requires the network.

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
- **Recognition is cloud-based.** Fully offline recognition would mean swapping in Vosk or Whisper.
- **TTS voice differs by platform**, because `pyttsx3` uses SAPI5, NSSpeechSynthesizer, or espeak depending on your OS.

## Structure

```
voice-assistant-in-python/
├── README.md
├── LICENSE
├── requirements.txt
└── voice_assistant.py     # recognizer, TTS engine, command dispatch
```

## Stack

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="SpeechRecognition" src="https://img.shields.io/badge/SpeechRecognition-4B8BBE?style=flat-square">
  <img alt="pyttsx3" src="https://img.shields.io/badge/pyttsx3-6A5ACD?style=flat-square">
  <img alt="PyAudio" src="https://img.shields.io/badge/PyAudio-2E7D32?style=flat-square">
</p>

## Author

[Syeda Dua Bukhari](https://github.com/syeda-duaa) — [portfolio](https://syeda-duaa.github.io) · [LinkedIn](https://www.linkedin.com/in/syeda-duaa-bukhari-783911352/)

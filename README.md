<div align="center">

# **Botix-S**
### Simple, customizable, and Easy-to-Use Discord chatbot.

![Progress](https://img.shields.io/badge/Progress-Working-brightgreen)
![Documentation Status](https://img.shields.io/badge/Docs-Maintained-blue)
![Version](https://img.shields.io/badge/Version-0.1.0-orange)
![Python](https://img.shields.io/badge/Language-Python-blue)
![Discord](https://img.shields.io/badge/Platform-Discord-5865F2)
</div>

---
<div align="center">

## 📌 About
</div>

- **Botix-S** is a lightweight Discord chatbot to automate coversations using predefined questions and answers.
- It follows a simple approach: questions and answers are storedin a structured JSON file, allowing responses to be customized without changing the main chatbot logic.
- The project aims to provide a beginner-friendly foundation for Discord bot development while gradually envolving toward a more flexible and customizable chatbot system.

<div align="center">

## 🚀 Current Progress
</div>

- The current version of Botix-S focuses on establishing a working Discord chatbot and maintaining a simple, understandable codebase.

**Implemented so far**:

- Discord bot creation and integration.
- Discord API communication through discord.py.
- Automatic message recieving and response handling.
- JSON-based question-and-answer storage.
- Question matching and automated replies.
- Secure bot token management using enviourment variables.
- Modular Python project structure.
- Discord Message Content Intent Configuration.
- Git and Github version control.
- Improvements to response loading and message matching.

<div align="center">

## ⚙️ How Botix-S Works
</div>

Botix-S follows a straightforward response-based architecture.
```
       Discord User
             |
             v
       User Message
             |
             v
          Botix-S
             |
             v
       responses.json
             |
             v
      Question Matching
             |
             v
       Matching Answer
             |
             v
       Discord Reply
```  
**When a user sends a message in a Discord channel**:

1. Botix-S recieves the message through the Discord Gateway.
2. The message is checked against the stored questions.
3. A matching question is identified.
4. The corresponding answer is sent to the Discord channel.

**important**: Botix-S only respond to questions for which predefined answers  are saved in data/responses.json. It does not currently generate independent  AI-based answers.

<div align="center">

## 📂 Project Structure
</div>

```
Botix-S/
│
├── assets/
│
├── data/
│   └── responses.json
│
├── docs/
│
├── snippets/
│
├── src/
│   └── bot.py
│
├── .gitignore
├── .env.example
├── requirements.txt
└── README.md
```

<div align="center">

## 🛠️ Technologies Used
</div>

<div align="center">

| Technology | Purpose |
|---|---|
| Python | Core programmming language |
| discord.py | Python library for Discord integration |
| Discord API | Communication with Discord |
| JSON | Question-and-answer storage |
| python-dotenv | Enviourment variable management |
</div>

<div align="center">

## ⚙️ Installation & Setup
</div>

> 1. Clone the Repo: git clone https://github.com/vaibhsh17/botix-s.git


<div align="center">

## 📌 Current Limitations
</div>

Botix-S is currently a basic response-based chatbot.

**Its current limitations include**:

- Responses depend on predefined questions and answers.
- New Q & A entries must be added to the JSON data.
- It does not currently use an AI model.
- Unknown questions do not have a dedicated fallback response.
- The bot runs only while its Python process remains active.

These limitations define the current development stage and provide opportunities for future improvements.

<div align="center">

## 🌱 Vision & Future Imporvements
</div>

Botix-S aim to envolve from a basic response-based Discord chatbot into a more flexible and customizable chatbot system.

**Planned improvements**:

- Fallback responses for unknown questions.
- Smarter question matching.
- Improved error handling and validation.
- Duplicate question detection.
- Dynamic response management.
- Web-based chatbot dashboard.
- No-code question-and-answer management.
- Multiple chatbot configurations.
- Optional AI integration.
- Cloud-based deployment.
- Bot usage statistics.

<div align="center">

## 📘About This Version
</div>

**v0.1.0 — Initial Working Version**

This version  establishes the core functionality of Botix-S, including Discord interation, message handling, JSON-based response storage, and automated replies.

The next development stages will focus on improving response management, relaibility, and customization

<div align="center">

## 🧭 Project Philosophy
</div>

Botix-S is built around a simple idea:

"**Keep the logic simple. Make customization easier. Build for growth.**"

- The project starts with the fundamentals of chatbot development while maintaining a structure that can be extended with more advanced functionality over time.

# 🏢 The Dev Team Dream: Automated Contextual Translation
(Mexican Enterprise Edition)

Disclaimer: No developers were harmed in the making of this repo. We're just keeping it real, compa. This project is a satirical yet technically robust take on corporate dynamics in a Mexican tech office.

# 🎯 El Problema (The Problem)
"The communication gap between technical (Backend) teams and non-technical stakeholders (Managers/Clients) causes friction and wasted time."

In the real world, technical incidents are complex. Engineers speak in logs and stack traces; Clients need empathy and clear summaries. Translating one to the other is a manual, painful process that leads to burnout and ☎️"teléfono descompuesto".

# 💡 La Solución (The Solution)
The Dev Team Dream is a Multi-Agent Orchestration System designed to automate this translation layer. It uses a hierarchy of specialized AI agents to:

🐾 Analyze Intent: A Manager Agent determines if a request is technical or informational.

🐾 Execute Technical Tasks: A Senior Agent performs the deep-dive investigation using tools.

🐾 Humanize Output: A Junior Agent translates technical findings into user-friendly, empathetic reports.

It's a playground to explore Agentic Workflows, including Dynamic Routing, Tool Use, and Sequential Delegation patterns. O sea, we made AI agents act like a real, slightly dysfunctional, but effective "Godínez" team.

# 👥 El Equipo (The Agent Squad)
Meet the specialized agents powering this architecture.

👔 Mr. Godínez (The Orchestrator / Router)
Role: Project Manager.

Function: He is the brain of the operation. He analyzes incoming "tickets" using JSON-based reasoning to decide who gets the work (asignado_a) and rewrites the instruction for the specific worker.

Personality: Loves corporate Spanglish ("Sinergia", "Bomberazo", "ASAP").

Model: gemini-2.5-pro

☕ Beto (The Senior Backend Dev)
Role: Technical Worker & Tool User.

Function: Handles complex queries, code generation, and root cause analysis. He has access to the Python Sandbox Tool and a special Delegation Tool.

Personality: Burnt-out, cynical, hates meetings. He provides the "Hard Truth" (Technical Data).

Model: gemini-2.5-pro

✨ Laura (The Junior Dev / Communicator)
Role: Humanizer & Summarizer.

Function: Translates Beto's grumpy technical reports into "Family Friendly" updates for the user. She uses a Sentiment Injection Tool to keep the peace.

Personality: Gen-Z, uses emojis, speaks in internet slang ("Slay", "Literal"), and tries to fix everything with positive vibes.

Model: gemini-2.5-flash-lite (Optimized for speed/cost).

# ⚙️ Arquitectura y Flujo (How it Works)
This project implements a Sequential Chain with Inter-Agent Delegation:

1.- The Request (El Ticket): The user submits a request (e.g., "Analyze this DB failure").

2.- Intent Classification (La Orden): Godínez analyzes the intent. If it's technical, he    routes it to Beto.

3.- Technical Execution (La Talacha): Beto executes the task using his Code Tools. However, if the output requires "soft skills" (like a nice report), he refuses to do it.

4.- The Hand-Off (El Rebase): Beto triggers his custom tool: delegar_a_laura().

5.- Sequential Chaining: The Orchestrator intercepts this signal and passes Beto's technical output as context to Laura.

6.- The Deliverable (El Entregable): Laura rewrites the data into a friendly format. The final response + the "Internal Chisme" (Observability Log) is presented to the user.

🚀 Key Features (Kaggle Capstone Criteria)
This project fulfills the "Enterprise Agents" track requirements by implementing:

✅ Multi-Agent System: Hierarchical structure with a Router (Godínez) and specialized Workers.

✅ Sequential Agents: Implementation of a Technical -> Non-Technical hand-off pipeline.

✅ Custom Tools: Agents use Python functions (herramienta_programar, calmar_las_aguas) to augment capabilities.

✅ Context Engineering: Extensive System Prompting to enforce "Mexican-Coded" personas and strict output formats (JSON).

✅ Observability: A real-time "Decision Log" that exposes the internal reasoning and inter-agent chat to the user.

# 🛠️ Para Echarlo a Andar (Installation)
Follow these steps to get the office up and running.

1. **Clone the repo, obviously:**
```bash
        git clone https://github.com/NasabeSanchez/The-Dev-team-dream-Mexican-Enterprise-Edition-.git
        cd The_dev_team_dream
```
        
2. **Create a virtual environment (be professional):**
```bash
        python -m venv venv
        source venv/bin/activate  # On Windows: venv\Scripts\activate
```
3. **Install dependencies:**
```bash
        pip install -r requirements.txt
```
4. **Set up your secrets: Create a .env file in the root (copy from .env.example) and add your Google API key (from AI studio):**
```bash
        GOOGLE_API_KEY="your_actual_api_key"
```
5. **Run the Office (¡A trabajar!):**
```bash
        python -m src.cli
```

📂 Project Structure
```text
The_dev_team_dream/
├── config               # Configuration management
├── src/
│   ├── agents/          # The brains (Beto, Laura, Godinez logic)
│   ├── orquestation/    # The spinal cord (Router logic & State management)       
│   ├── tools/           # The hands (Python scripts, delegation signals)
│   ├── cli.py           # The entry point
│   └── main.py          # The configuration of the cli ambient
├── env.example          # Your secrets
├── README.md            # You are here
├── requirements.txt     # Dependencies
└── .gitignore           # Gitignore
```

Made with 💻, 🍵, and a lot of patience by [Natalia_Sanchez_Benitez].




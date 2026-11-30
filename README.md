# 🤖 AI Agent Dashboard

An intelligent AI-powered application built using **Python, Streamlit, LangChain, Groq, and Exa Search**. This project combines two independent AI agents in a single dashboard: a Web Search Agent and an Expense Compliance Agent.

The application provides real-time web research and automated expense policy checking through a simple, user-friendly interface.

## 🚀 Features

### 🌐 1. Web Search Agent
- Search the web for the latest news, technology, companies, and general information.
- Uses Exa Search to retrieve relevant web results.
- Uses Groq LLM to generate concise and informative answers.
- Displays search results with source links.
- Maintains independent search history.
- Clear History functionality.

### 🛡️ 2. Expense Compliance Agent
- Evaluates employee expenses against company expense policies.
- Uses a custom `expense_policy.md` file as its knowledge source.
- Provides compliance decisions:
  - ALLOWED
  - NOT ALLOWED
  - NEEDS APPROVAL
- Explains decisions based on the company expense policy.
- Maintains independent expense-checking history.
- Clear History functionality.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangChain | AI agent orchestration |
| Groq | Large Language Model inference |
| Exa Search | Web search and information retrieval |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

The application contains two independent AI agents connected to a common Streamlit dashboard.

```text
                 AI Agent Dashboard
                         |
                  Streamlit UI
                         |
              ---------------------
              |                   |
         Web Search         Expense Compliance
            Agent                 Agent
              |                   |
         Exa Search          Expense Policy
              |                   |
              ---------------------
                         |
                     Groq LLM
                         |
                  AI Generated Output
```

## 📂 Project Structure

```text
AI-Agent-Dashboard/
│
├── app.py                  # Main Streamlit application
├── expense_policy.md       # Company expense policy
├── .env                    # API keys and secrets
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── .gitignore              # Git ignored files
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd AI-Agent-Dashboard
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys

Create a `.env` file in the project root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
EXA_SEARCH_API_KEY=your_exa_api_key
```

Get your API keys from:

- Groq: https://console.groq.com/
- Exa Search: https://exa.ai/

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

### Step 5: Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📦 Requirements

Your `requirements.txt` should include:

```text
streamlit
python-dotenv
langchain
langchain-groq
langchain-exa
```

## 🖥️ Application Usage

### Web Search Agent

1. Open the Web Search tab.
2. Enter your search query.
3. Click the Search Web button.
4. View the AI-generated response and source links.
5. Use Clear History to remove previous search results.

### Expense Compliance Agent

1. Open the Expense Compliance tab.
2. Enter an employee expense description.
3. Click the Check button.
4. Review the compliance decision and explanation.
5. Use Clear History to remove previous expense checks.

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file should be excluded from version control.
- Expense decisions are based on the configured company expense policy.
- The application does not automatically approve or reimburse expenses.

## 👨‍💻 Author

**Arghyadeep Manna**

AI Agent Development | Python | LangChain | Streamlit

---

⭐ If you find this project interesting, feel free to explore and contribute!
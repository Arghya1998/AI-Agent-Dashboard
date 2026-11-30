import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_exa import ExaSearchResults


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Agent Dashboard",
    page_icon="🤖",
    layout="wide"
)

load_dotenv()


# ==========================================
# 2. INITIALIZE AGENTS
# ==========================================

@st.cache_resource
def initialize_agents():

    groq_api_key = os.getenv("GROQ_API_KEY")
    exa_api_key = os.getenv("EXA_SEARCH_API_KEY")

    if not groq_api_key:
        raise ValueError("GROQ_API_KEY missing in .env")

    if not exa_api_key:
        raise ValueError("EXA_SEARCH_API_KEY missing in .env")

    # Initialize Groq LLM
    llm = ChatGroq(
        model="qwen/qwen3.8-27b",
        temperature=0
    )

    # ======================================
    # EXPENSE COMPLIANCE AGENT
    # ======================================

    policy_path = Path(__file__).parent / "expense_policy.md"

    if not policy_path.exists():
        raise FileNotFoundError(
            "expense_policy.md not found!"
        )

    expense_policy = policy_path.read_text(
        encoding="utf-8"
    )

    compliance_agent = create_agent(
        name="compliance_agent",
        model=llm,
        tools=[],
        system_prompt=(
            "You are a strict corporate expense compliance assistant. "
            "Answer using ONLY the company expense policy below. "
            "Start with ALLOWED, NOT ALLOWED or NEEDS APPROVAL. "
            "Explain your decision clearly and mention the relevant "
            "policy section. If the policy does not provide enough "
            "information, say so instead of inventing a rule.\n\n"
            + expense_policy
        )
    )

    # ======================================
    # WEB SEARCH AGENT
    # ======================================

    exa_search = ExaSearchResults(
        exa_api_key=exa_api_key
    )

    @tool
    def search_web(query: str) -> str:
        """Search the web for current information and news."""

        results = exa_search.invoke({
            "query": query,
            "num_results": 3,
            "text_contents_options": {
                "max_characters": 500
            }
        })

        return "\n\n".join(
            f"Title: {page.title}\n"
            f"URL: {page.url}\n"
            f"Content: {page.text}"
            for page in results.results
        )

    web_search_agent = create_agent(
        name="web_search_agent",
        model=llm,
        tools=[search_web],
        system_prompt=(
            "You are a web research assistant. "
            "Always use the search_web tool before answering. "
            "Summarize findings clearly using bullet points. "
            "Include source titles and clickable source URLs. "
            "Do not invent information or sources."
        )
    )

    return web_search_agent, compliance_agent


# ==========================================
# 3. SESSION STATE INITIALIZATION
# ==========================================

if "web_history" not in st.session_state:
    st.session_state.web_history = []

if "expense_history" not in st.session_state:
    st.session_state.expense_history = []


# ==========================================
# 4. CLEAR HISTORY CALLBACKS
# ==========================================

def clear_web_history():

    st.session_state.web_history = []
    st.session_state.web_query = ""


def clear_expense_history():

    st.session_state.expense_history = []
    st.session_state.expense_query = ""


# ==========================================
# 5. APPLICATION HEADER
# ==========================================

st.title("🤖 AI Agent Dashboard")

st.markdown(
    "An intelligent application powered by "
    "**LangChain, Groq, Exa Search and Streamlit.**"
)

st.divider()


# ==========================================
# 6. LOAD AGENTS
# ==========================================

try:

    web_search_agent, compliance_agent = initialize_agents()

except Exception as e:

    st.error(f"Agent initialization failed: {e}")
    st.stop()


# ==========================================
# 7. CREATE TWO TABS
# ==========================================

web_tab, expense_tab = st.tabs([
    "🌐 Web Search",
    "🛡️ Expense Compliance"
])


# ==========================================
# TAB 1: WEB SEARCH AGENT
# ==========================================

with web_tab:

    st.header("🌐 Web Search Agent")

    st.write(
        "Search the web for the latest news, "
        "technology, companies and general information."
    )

    # Search input
    web_query = st.text_input(
        "Ask about a search",
        placeholder="Example: What are the latest AI developments?",
        key="web_query"
    )

    # Check button
    if st.button(
        "Search",
        key="web_check"
    ):

        if not web_query.strip():

            st.warning("Please enter a search query.")

        else:

            with st.spinner("Searching the web..."):

                try:

                    response = web_search_agent.invoke({
                        "messages": [
                            {
                                "role": "user",
                                "content": web_query
                            }
                        ]
                    })

                    answer = response["messages"][-1].content

                    st.session_state.web_history.append({
                        "question": web_query,
                        "answer": answer
                    })

                except Exception as e:

                    st.error(f"Web search failed: {e}")

    # Display search results
    if st.session_state.web_history:

        st.markdown("---")

        for index, item in enumerate(
            reversed(st.session_state.web_history)
        ):

            st.markdown("**Search Result:**")

            st.markdown(item["answer"])

            if index < len(st.session_state.web_history) - 1:
                st.divider()

    # Clear history at bottom
    st.markdown("---")

    st.button(
        "🗑️ Clear History",
        key="clear_web",
        on_click=clear_web_history
    )


# ==========================================
# TAB 2: EXPENSE COMPLIANCE AGENT
# ==========================================

with expense_tab:

    st.header("🛡️ Expense Compliance Agent")

    st.write(
        "Check whether an employee expense complies "
        "with your company's expense policy."
    )

    # Expense input
    expense_query = st.text_input(
        "Ask about an expense",
        placeholder="Example: Can I expense a $380 taxi ride to the airport?",
        key="expense_query"
    )

    # Check button
    if st.button(
        "Check",
        key="expense_check"
    ):

        if not expense_query.strip():

            st.warning("Please enter an expense description.")

        else:

            with st.spinner("Checking expense policy..."):

                try:

                    response = compliance_agent.invoke({
                        "messages": [
                            {
                                "role": "user",
                                "content": expense_query
                            }
                        ]
                    })

                    answer = response["messages"][-1].content

                    st.session_state.expense_history.append({
                        "question": expense_query,
                        "answer": answer
                    })

                except Exception as e:

                    st.error(f"Compliance check failed: {e}")

    # Display compliance results
    if st.session_state.expense_history:

        st.markdown("---")

        for index, item in enumerate(
            reversed(st.session_state.expense_history)
        ):

            st.markdown("**Compliance Result:**")

            st.markdown(item["answer"])

            if index < len(st.session_state.expense_history) - 1:
                st.divider()

    # Clear history at bottom
    st.markdown("---")

    st.button(
        "🗑️ Clear History",
        key="clear_expense",
        on_click=clear_expense_history
    )


# ==========================================
# END OF APPLICATION
# ==========================================



# ==========================================
# 8. FLOATING BOTTOM-RIGHT STREAMLIT BADGE
# ==========================================

st.markdown(
    """
    <style>
    .sp-badge-wrap {
        position: fixed;
        right: 0;
        bottom: 0;
        z-index: 999999;
        font-family: inherit;
    }

    .sp-badge-link {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 13px;
        min-height: 52px;
        padding: 0 18px 0 22px;
        color: #ffffff !important;
        background: #ff4b5c;
        font-size: 14px;
        font-weight: 600;
        text-decoration: none !important;
        border-radius: 9px 0 0 0;
        box-shadow: 0 2px 12px rgba(0,0,0,.18);
        transition: background .2s ease;
    }

    .sp-badge-link:hover {
        background: #f13d50;
        color: #ffffff !important;
    }

    .sp-crown {
        width: 24px;
        height: 24px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 21px;
        line-height: 1;
    }

    @media (max-width: 480px) {
        .sp-badge-link {
            min-height: 46px;
            padding: 0 13px 0 16px;
            font-size: 12px;
        }
    }
    </style>

    <div class="sp-badge-wrap">
      <a class="sp-badge-link"
         href="https://streamlit.io/cloud"
         target="_blank"
         rel="noopener noreferrer"
         aria-label="Hosted with Streamlit - open Streamlit Community Cloud">
        <span>Hosted with Streamlit</span>
        <span class="sp-crown" aria-hidden="true">♛</span>
      </a>
    </div>
    """,
    unsafe_allow_html=True
)
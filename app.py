
# ============================================================
# Multi-Agent Research Assistant
# Streamlit Frontend
# ============================================================

import streamlit as st
import time

from src.agent.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain,
)


# ============================================================
# 1. Page Configuration
# ============================================================

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# 2. Custom CSS - Clean, Professional Research Workspace
# ============================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #f4f7fb;
        --surface: #ffffff;
        --text: #172b4d;
        --muted: #65748b;
        --primary: #2459a9;
        --primary-hover: #194785;
        --border: #dce4f0;
        --success: #15803d;
    }

    /* Application background */
    .stApp {
        background: var(--bg);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }

    /* Main content width */
    .block-container {
        max-width: 1240px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* General typography */
    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--text) !important;
    }

    p, li, label {
        color: var(--text);
    }

    /* Hero section */
    .hero {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 32px;
        margin-bottom: 24px;
        box-shadow: 0 5px 20px rgba(31, 55, 90, 0.04);
    }

    .hero-label {
        color: var(--primary);
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .hero-title {
        color: var(--text);
        font-family: 'Manrope', sans-serif;
        font-size: clamp(28px, 4vw, 42px);
        font-weight: 800;
        line-height: 1.2;
        margin: 0 0 12px 0;
    }

    .hero-description {
        color: var(--muted);
        font-size: 16px;
        line-height: 1.8;
        max-width: 760px;
        margin: 0;
    }

    /* Section headings */
    .section-heading {
        font-family: 'Manrope', sans-serif;
        font-size: 21px;
        font-weight: 800;
        color: var(--text);
        margin: 24px 0 6px 0;
    }

    .section-description {
        color: var(--muted);
        font-size: 14px;
        line-height: 1.7;
        margin-bottom: 18px;
    }

    /* Input card */
    .input-card {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 18px;
    }

    /* Input fields */
    .stTextInput input,
    .stTextArea textarea {
        background: #ffffff !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 2px rgba(36, 89, 169, 0.12) !important;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background: var(--primary);
        color: #ffffff;
        border: 1px solid var(--primary);
        border-radius: 10px;
        min-height: 44px;
        font-weight: 700;
        transition: background 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: var(--primary-hover);
        border-color: var(--primary-hover);
        color: #ffffff;
    }

    /* Workflow cards */
    .step-card {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 18px;
        min-height: 145px;
        margin-bottom: 12px;
    }

    .step-number {
        color: var(--primary);
        font-family: 'Manrope', sans-serif;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }

    .step-title {
        color: var(--text);
        font-family: 'Manrope', sans-serif;
        font-size: 16px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .step-description {
        color: var(--muted);
        font-size: 13px;
        line-height: 1.65;
    }

    /* Results */
    .result-panel {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 22px;
        margin-bottom: 16px;
    }

    .result-label {
        color: var(--primary);
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .report-content {
        color: var(--text);
        font-size: 15px;
        line-height: 1.85;
    }

    /* Expanders */
    [data-testid="stExpander"] {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 12px;
        margin-bottom: 12px;
    }

    /* Status and alerts */
    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* Divider */
    hr {
        border-color: var(--border);
    }

    /* Footer */
    .footer {
        text-align: center;
        color: var(--muted);
        font-size: 12px;
        padding: 24px 0 8px 0;
    }

    /* Mobile layout */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem;
        }

        .hero {
            padding: 22px;
        }

        .input-card {
            padding: 16px;
        }

        .hero-title {
            font-size: 29px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 3. Session State
# ============================================================

# Store results between Streamlit reruns.
if "results" not in st.session_state:
    st.session_state["results"] = {}

if "running" not in st.session_state:
    st.session_state["running"] = False

if "done" not in st.session_state:
    st.session_state["done"] = False

if "last_topic" not in st.session_state:
    st.session_state["last_topic"] = ""


# ============================================================
# 4. Helper Functions
# ============================================================

def extract_agent_output(agent_result: dict) -> str:
    """
    Extract readable content from a LangChain agent response.

    create_agent commonly returns a dictionary containing
    a list of messages. The final message normally contains
    the agent's final response.
    """
    messages = agent_result.get("messages", [])

    if not messages:
        return "The agent did not return any messages."

    # Search backwards for the latest non-empty message.
    for message in reversed(messages):
        content = getattr(message, "content", "")

        if isinstance(content, str) and content.strip():
            return content.strip()

        # Handle structured content blocks when present.
        if isinstance(content, list):
            text_parts = []

            for block in content:
                if isinstance(block, dict):
                    if block.get("type") == "text":
                        text_parts.append(block.get("text", ""))
                elif isinstance(block, str):
                    text_parts.append(block)

            combined_text = "\n".join(
                part for part in text_parts if part
            ).strip()

            if combined_text:
                return combined_text

    return "The agent completed without returning readable text."


def create_research_text(
    search_results: str,
    scraped_content: str,
) -> str:
    """
    Combine search results and extracted webpage content
    into a single research context for the writer.
    """
    return (
        "SEARCH RESULTS\n"
        "==============\n\n"
        f"{search_results}\n\n"
        "DETAILED SCRAPED CONTENT\n"
        "========================\n\n"
        f"{scraped_content}"
    )


def run_research_pipeline(topic: str) -> dict:
    """
    Run the four-stage research workflow.

    Search Agent -> Reader Agent -> Writer Chain -> Critic Chain
    """
    results = {}

    # --------------------------------------------------------
    # Step 1: Search Agent
    # --------------------------------------------------------
    with st.status(
        "Step 1 of 4: Searching for relevant information...",
        expanded=True,
    ) as status:

        st.write("Finding information related to your research topic.")

        search_agent = build_search_agent()

        search_response = search_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Find recent, reliable, and relevant information "
                    f"about the following research topic: {topic}\n\n"
                    "Return the most useful findings with source titles, "
                    "URLs, and supporting details."
                )
            ]
        })

        results["search"] = extract_agent_output(search_response)

        status.update(
            label="Step 1 of 4: Web search completed",
            state="complete",
            expanded=False,
        )

    # --------------------------------------------------------
    # Step 2: Reader Agent
    # --------------------------------------------------------
    with st.status(
        "Step 2 of 4: Reading relevant sources...",
        expanded=True,
    ) as status:

        st.write("Selecting a relevant URL and extracting webpage content.")

        reader_agent = build_reader_agent()

        reader_response = reader_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Research topic: {topic}\n\n"
                    "Review the following search results. Select the most "
                    "relevant accessible source URL and use the scraping "
                    "tool to extract its content. Prefer a source that "
                    "directly supports the research topic. Clearly state "
                    "the URL you selected and summarize the extracted "
                    "content.\n\n"
                    f"Search Results:\n{results['search']}"
                )
            ]
        })

        results["reader"] = extract_agent_output(reader_response)

        status.update(
            label="Step 2 of 4: Source reading completed",
            state="complete",
            expanded=False,
        )

    # --------------------------------------------------------
    # Step 3: Writer Chain
    # --------------------------------------------------------
    with st.status(
        "Step 3 of 4: Writing the research report...",
        expanded=True,
    ) as status:

        st.write("Combining the search findings and extracted content.")

        research_combined = create_research_text(
            search_results=results["search"],
            scraped_content=results["reader"],
        )

        results["research"] = research_combined

        results["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research_combined,
        })

        status.update(
            label="Step 3 of 4: Report generation completed",
            state="complete",
            expanded=False,
        )

    # --------------------------------------------------------
    # Step 4: Critic Chain
    # --------------------------------------------------------
    with st.status(
        "Step 4 of 4: Reviewing the report...",
        expanded=True,
    ) as status:

        st.write("Evaluating report quality and identifying improvements.")

        # Supply all three variables. This supports a critic prompt
        # that expects topic, research, and report.
        results["feedback"] = critic_chain.invoke({
            "topic": topic,
            "research": research_combined,
            "report": results["report"],
        })

        status.update(
            label="Step 4 of 4: Report review completed",
            state="complete",
            expanded=False,
        )

    return results


# ============================================================
# 5. Hero Section
# ============================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">AI-Powered Research Workspace</div>
        <div class="hero-title">Multi-Agent Research Assistant</div>
        <p class="hero-description">
            Research a topic, explore relevant sources, generate a structured
            report, and review its quality through a coordinated
            multi-agent workflow.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 6. Research Workflow Overview
# ============================================================

st.markdown(
    """
    <div class="section-heading">How it works</div>
    <div class="section-description">
        Four coordinated stages take your topic from initial search
        to a reviewed research report.
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3, col4 = st.columns(4)

workflow_steps = [
    (
        col1,
        "01",
        "Search",
        "Find relevant web sources and gather initial research findings.",
    ),
    (
        col2,
        "02",
        "Read",
        "Extract useful information from a selected webpage.",
    ),
    (
        col3,
        "03",
        "Write",
        "Generate a structured report from the collected research.",
    ),
    (
        col4,
        "04",
        "Review",
        "Evaluate the report and identify strengths and improvements.",
    ),
]

for column, number, title, description in workflow_steps:
    with column:
        st.markdown(
            f"""
            <div class="step-card">
                <div class="step-number">STAGE {number}</div>
                <div class="step-title">{title}</div>
                <div class="step-description">{description}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# 7. Research Topic Input
# ============================================================

st.markdown(
    """
    <div class="section-heading">Start your research</div>
    <div class="section-description">
        Enter a focused research question or topic for better results.
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container(border=True):

    topic = st.text_input(
        "Research topic",
        placeholder=(
            "Example: Recent advances in medical image segmentation"
        ),
        help=(
            "Use a specific topic or question to help the agents "
            "find more relevant information."
        ),
        key="research_topic_input",
    )

    with st.expander("Example research topics"):
        st.markdown(
            """
            - Recent advances in medical image segmentation
            - Vision-language models for healthcare
            - Anomaly detection using deep learning
            - Retrieval-Augmented Generation (RAG) systems
            - Lightweight CNN architectures for computer vision
            """
        )

    run_button = st.button(
        "Run Research Workflow",
        type="primary",
        use_container_width=True,
        disabled=st.session_state["running"],
    )


# ============================================================
# 8. Execute Research Workflow
# ============================================================

if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic before continuing.")

    else:
        # Clear old results before starting a new research task.
        st.session_state["results"] = {}
        st.session_state["done"] = False
        st.session_state["last_topic"] = topic.strip()
        st.session_state["running"] = True

        try:
            with st.spinner("Running your research workflow..."):

                new_results = run_research_pipeline(topic.strip())

            # Save the completed results to session state.
            st.session_state["results"] = new_results
            st.session_state["done"] = True

            st.success("Your research workflow completed successfully.")

        except Exception as error:
            st.session_state["results"] = {}
            st.session_state["done"] = False

            st.error(
                "The research workflow could not be completed. "
                "Check the error details below."
            )

            with st.expander("Technical error details"):
                st.code(str(error))

        finally:
            st.session_state["running"] = False


# ============================================================
# 9. Display Research Results
# ============================================================

if st.session_state["done"]:

    results = st.session_state["results"]

    st.divider()

    st.markdown(
        """
        <div class="section-heading">Research results</div>
        <div class="section-description">
            Review the collected findings, extracted source content,
            generated report, and critic feedback.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        f"Research topic: {st.session_state['last_topic']}"
    )

    # --------------------------------------------------------
    # Search Results
    # --------------------------------------------------------
    with st.expander("Stage 1 — Search results", expanded=False):
        st.markdown(results.get(
            "search",
            "No search results are available.",
        ))

    # --------------------------------------------------------
    # Scraped Content
    # --------------------------------------------------------
    with st.expander("Stage 2 — Extracted source content", expanded=False):
        st.markdown(results.get(
            "reader",
            "No extracted content is available.",
        ))

    # --------------------------------------------------------
    # Final Research Report
    # --------------------------------------------------------
    st.markdown(
        """
        <div class="section-heading">Final research report</div>
        """,
        unsafe_allow_html=True,
    )

    report = results.get(
        "report",
        "No research report was generated.",
    )

    with st.container(border=True):
        st.markdown(report)

    # --------------------------------------------------------
    # Critic Feedback
    # --------------------------------------------------------
    st.markdown(
        """
        <div class="section-heading">Report evaluation</div>
        <div class="section-description">
            Feedback generated by the critic chain.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.markdown(results.get(
            "feedback",
            "No review feedback is available.",
        ))

    # --------------------------------------------------------
    # Download Report
    # --------------------------------------------------------
    report_markdown = (
        f"# Research Report\n\n"
        f"**Topic:** {st.session_state['last_topic']}\n\n"
        f"---\n\n"
        f"{report}\n\n"
        f"---\n\n"
        f"## Critic Feedback\n\n"
        f"{results.get('feedback', 'No feedback available.')}\n"
    )

    st.download_button(
        label="Download Research Report (.md)",
        data=report_markdown,
        file_name="research_report.md",
        mime="text/markdown",
        use_container_width=True,
    )


# ============================================================
# 10. Footer
# ============================================================

st.markdown(
    """
    <div class="footer">
        Multi-Agent Research Assistant · Built with Streamlit and LangChain
    </div>
    """,
    unsafe_allow_html=True,
)

# Run the application __ streamlit run app.py
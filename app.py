import streamlit as st
import sys
from agent import run_travel_agent, MCP_SERVERS
import requests

# Configuration de la page
st.set_page_config(
    page_title="Agentic Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# Style CSS personnalisé
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .tool-status {
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.25rem 0;
    }
    .status-online {
        background-color: #d4edda;
        color: #155724;
    }
    .status-offline {
        background-color: #f8d7da;
        color: #721c24;
    }
    </style>
""", unsafe_allow_html=True)

# En-tête
st.markdown('<h1 class="main-header">✈️ Agentic Travel Planner</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Plan your perfect trip with AI-powered assistance using MCP tools</p>', unsafe_allow_html=True)

# Sidebar - Statut des serveurs MCP
with st.sidebar:
    st.header("🔧 MCP Servers Status")
    
    def check_server_status(name: str, url: str) -> bool:
        """Vérifier si un serveur MCP est en ligne"""
        try:
            response = requests.get(f"{url}/tools", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    for name, url in MCP_SERVERS.items():
        status = check_server_status(name, url)
        status_class = "status-online" if status else "status-offline"
        status_text = "🟢 Online" if status else "🔴 Offline"
        st.markdown(
            f'<div class="tool-status {status_class}"><b>{name.capitalize()}</b>: {status_text}</div>',
            unsafe_allow_html=True
        )
    
    st.markdown("---")
    st.header("📝 Example Queries")
    st.markdown("""
    - Plan a 5-day trip to Barcelona with budget in EUR
    - I want to visit Paris for 7 days in July
    - Plan a week in Tokyo with activities and budget
    - Give me a 3-day Rome itinerary with weather info
    """)
    
    st.markdown("---")
    st.header("ℹ️ About")
    st.info("""
    This application demonstrates **Agentic AI** using:
    - **LangChain** for agent orchestration
    - **MCP** (Model Context Protocol) for tool integration
    - **ReAct** reasoning pattern
    - Multiple specialized tools
    """)

# Zone principale
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🗺️ Plan Your Trip")
    
    # Zone de saisie
    user_query = st.text_area(
        "Describe your travel plans:",
        height=100,
        placeholder="E.g., Plan a 5-day trip to Barcelona with estimated budget and suggested activities"
    )
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        plan_button = st.button("🚀 Plan My Trip", type="primary", use_container_width=True)
    with col_btn2:
        clear_button = st.button("🗑️ Clear", use_container_width=True)

with col2:
    st.header("⚙️ Options")
    
    show_reasoning = st.checkbox("Show agent reasoning steps", value=True)
    show_tool_calls = st.checkbox("Show tool calls", value=True)

# Traitement de la requête
if clear_button:
    st.rerun()

if plan_button and user_query:
    with st.spinner("🤔 Agent is planning your trip..."):
        result = run_travel_agent(user_query)
        
        if result["success"]:
            # Afficher le résultat final
            st.success("✅ Travel plan generated successfully!")
            
            # Onglets pour organiser l'information
            tab1, tab2, tab3 = st.tabs(["📋 Travel Plan", "🔍 Agent Reasoning", "🛠️ Tool Calls"])
            
            with tab1:
                st.markdown("### Your Personalized Travel Plan")
                st.markdown(result["output"])
            
            with tab2:
                if show_reasoning and "intermediate_steps" in result:
                    st.markdown("### Agent Thought Process")
                    
                    if result["intermediate_steps"]:
                        for i, step in enumerate(result["intermediate_steps"], 1):
                            with st.expander(f"Step {i}: {step[0].tool}", expanded=False):
                                st.markdown(f"**Tool:** `{step[0].tool}`")
                                st.markdown(f"**Input:** {step[0].tool_input}")
                                st.markdown(f"**Output:** {step[1]}")
                    else:
                        st.info("No intermediate steps recorded")
                else:
                    st.info("Enable 'Show agent reasoning steps' to see the thought process")
            
            with tab3:
                if show_tool_calls and "intermediate_steps" in result:
                    st.markdown("### Tool Invocations")
                    
                    if result["intermediate_steps"]:
                        tool_stats = {}
                        for step in result["intermediate_steps"]:
                            tool_name = step[0].tool
                            tool_stats[tool_name] = tool_stats.get(tool_name, 0) + 1
                        
                        st.markdown("**Tools Used:**")
                        for tool, count in tool_stats.items():
                            st.metric(tool, count, delta=f"{count} call(s)")
                        
                        st.markdown("---")
                        st.markdown("**Detailed Calls:**")
                        for i, step in enumerate(result["intermediate_steps"], 1):
                            st.markdown(f"**{i}.** `{step[0].tool}` → {step[0].tool_input}")
                    else:
                        st.info("No tool calls recorded")
                else:
                    st.info("Enable 'Show tool calls' to see tool usage")
        else:
            st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
            st.markdown(result["output"])

elif plan_button:
    st.warning("⚠️ Please describe your travel plans first!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>Built with ❤️ using LangChain, MCP, and Streamlit</p>
    <p><small>Lab: Agentic AI with External Tools - Travel Planning Assistant</small></p>
</div>
""", unsafe_allow_html=True)
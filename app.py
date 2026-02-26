import streamlit as st
from team.agent_team import AgentTeam

st.set_page_config(
    page_title="AI Agent Team",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp { background-color: #0f1117; color: #ffffff; }
    .chat-bubble {
        padding: 14px 18px; border-radius: 16px;
        margin: 8px 0; max-width: 80%;
        line-height: 1.6; font-size: 15px;
    }
    .user-bubble {
        background: linear-gradient(135deg, #1e3a5f, #2d5a8e);
        margin-left: auto; border-bottom-right-radius: 4px;
        border: 1px solid #2d5a8e;
    }
    .agent-bubble {
        background: #1e1e2e; border-bottom-left-radius: 4px;
    }
    .agent-badge {
        display: inline-block; padding: 2px 10px;
        border-radius: 20px; font-size: 12px;
        font-weight: bold; margin-bottom: 6px;
    }
    [data-testid="stSidebar"] {
        background-color: #161b27;
        border-right: 1px solid #2a2d3e;
    }
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #1e1e2e !important;
        color: #ffffff !important;
        border: 1px solid #3d4466 !important;
        border-radius: 12px !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #2d5a8e, #1e3a5f);
        color: white; border: none;
        border-radius: 10px; font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #3a7abd, #2d5a8e);
        transform: translateY(-1px);
    }
    .meeting-log {
        background: #1e1e2e; border-radius: 12px;
        padding: 16px; margin: 8px 0;
        border-left: 4px solid #4a9eff;
    }
    .main-title {
        text-align: center; font-size: 2em; font-weight: bold;
        background: linear-gradient(135deg, #4a9eff, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 4px;
    }
    .sub-title {
        text-align: center; color: #888;
        font-size: 0.9em; margin-bottom: 24px;
    }
    .status-online {
        display: inline-block; width: 8px; height: 8px;
        background: #22c55e; border-radius: 50%;
        margin-right: 6px; animation: pulse 2s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; } 50% { opacity: 0.4; }
    }
    .stTabs [data-baseweb="tab-list"] {
        background-color: #161b27;
        border-radius: 12px; padding: 4px;
    }
    .stTabs [data-baseweb="tab"] { color: #888; border-radius: 8px; }
    .stTabs [aria-selected="true"] {
        background-color: #2d5a8e !important; color: white !important;
    }
</style>
""", unsafe_allow_html=True)

AGENTS = {
    "pm":       {"name": "Alex",   "emoji": "🎯", "color": "#4a9eff", "full": "Product Manager"},
    "dev":      {"name": "Jordan", "emoji": "💻", "color": "#22c55e", "full": "Software Engineer"},
    "designer": {"name": "Sam",    "emoji": "🎨", "color": "#a855f7", "full": "UX/UI Designer"},
    "analyst":  {"name": "Riley",  "emoji": "📊", "color": "#f59e0b", "full": "Data Analyst"},
    "ops":      {"name": "Morgan", "emoji": "⚙️", "color": "#06b6d4", "full": "Operations Manager"},
}

if "team"          not in st.session_state: st.session_state.team = AgentTeam()
if "chat_histories" not in st.session_state: st.session_state.chat_histories = {k: [] for k in AGENTS}
if "meeting_logs"  not in st.session_state: st.session_state.meeting_logs = []
if "active_agent"  not in st.session_state: st.session_state.active_agent = "pm"

def add_message(agent_key, role, content):
    st.session_state.chat_histories[agent_key].append({"role": role, "content": content})

def render_chat_message(role, content, agent_key=None):
    if role == "user":
        st.markdown(f"""
        <div style="display:flex;justify-content:flex-end;margin:8px 0">
            <div class="chat-bubble user-bubble">
                <div style="font-size:12px;color:#94b4d4;margin-bottom:4px">나</div>
                {content}
            </div>
        </div>""", unsafe_allow_html=True)
    else:
        a = AGENTS[agent_key]
        st.markdown(f"""
        <div style="display:flex;justify-content:flex-start;margin:8px 0">
            <div class="chat-bubble agent-bubble"
                 style="border-left:4px solid {a['color']};max-width:80%">
                <div class="agent-badge"
                     style="background:{a['color']}22;color:{a['color']};margin-bottom:6px">
                    {a['emoji']} {a['name']} ({a['full']})
                </div>
                <div>{content}</div>
            </div>
        </div>""", unsafe_allow_html=True)

def render_meeting_entry(entry):
    akey = next((k for k, v in AGENTS.items() if v["name"] in entry.get("speaker","")), None)
    color = AGENTS[akey]["color"] if akey else "#888"
    emoji = AGENTS[akey]["emoji"] if akey else "🤖"
    st.markdown(f"""
    <div class="meeting-log" style="border-left-color:{color}">
        <div style="font-size:12px;color:{color};font-weight:bold;margin-bottom:6px">
            {emoji} {entry.get('speaker','?')}
            <span style="color:#666;font-weight:normal;margin-left:8px">
                [{entry.get('type','').upper()}]
            </span>
        </div>
        <div style="color:#e0e0e0;line-height:1.6">{entry.get('message','')}</div>
    </div>""", unsafe_allow_html=True)

# ── 사이드바 ──────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:10px 0 20px 0">
        <div style="font-size:2em">🤖</div>
        <div style="font-weight:bold;font-size:1.1em;color:white">Alpha Team</div>
        <div style="color:#666;font-size:0.8em">AI Agent System • Groq</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("**💬 채팅할 에이전트 선택:**")
    for key, info in AGENTS.items():
        if st.button(f"{info['emoji']}  {info['name']}  —  {info['full']}",
                     key=f"sb_{key}", use_container_width=True):
            st.session_state.active_agent = key
            st.rerun()

    st.markdown("---")
    st.markdown("""
    <div style="background:#1e1e2e;border-radius:8px;padding:10px;font-size:13px">
        <b style="color:#aaa">⚡ 현재 모델</b><br>
        <span style="color:#22c55e">●</span> llama-3.3-70b-versatile<br>
        <span style="color:#555;font-size:11px">Groq LPU • 무료</span>
    </div>""", unsafe_allow_html=True)

    st.markdown("---")
    if st.button("🗑️ 전체 메모리 초기화", use_container_width=True):
        st.session_state.team.reset_all()
        st.session_state.chat_histories = {k: [] for k in AGENTS}
        st.session_state.meeting_logs = []
        st.success("초기화 완료!")
        st.rerun()

# ── 메인 ─────────────────────────────────────────────
st.markdown('<div class="main-title">🤖 AI Agent Team System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">PM · Dev · Designer · Analyst · Ops — Powered by Groq</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["💬 1:1 채팅", "🗣️ 그룹 토론", "🏛️ 타운홀", "📋 회의록"])

# ── TAB 1: 1:1 채팅 ──────────────────────────────────
with tab1:
    active  = st.session_state.active_agent
    info    = AGENTS[active]
    history = st.session_state.chat_histories[active]

    c1, c2 = st.columns([1, 8])
    with c1:
        st.markdown(f"""
        <div style="font-size:3em;text-align:center;background:{info['color']}22;
             border-radius:50%;width:60px;height:60px;
             display:flex;align-items:center;justify-content:center;margin-top:4px">
            {info['emoji']}
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div style="padding-top:6px">
            <div style="font-size:1.3em;font-weight:bold;color:{info['color']}">
                <span class="status-online"></span>{info['name']}
            </div>
            <div style="color:#888;font-size:0.9em">{info['full']}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")

    chat_box = st.container(height=460)
    with chat_box:
        if not history:
            st.markdown(f"""
            <div style="text-align:center;color:#444;padding:80px 20px">
                <div style="font-size:3em">{info['emoji']}</div>
                <div style="margin-top:12px">
                    <b style="color:{info['color']}">{info['name']}</b>과 대화를 시작하세요
                </div>
                <div style="font-size:0.85em;margin-top:8px;color:#555">
                    {info['full']} 관점의 전문적인 답변을 드립니다
                </div>
            </div>""", unsafe_allow_html=True)
        else:
            for msg in history:
                render_chat_message(msg["role"], msg["content"], active)

    with st.form(key=f"form_{active}", clear_on_submit=True):
        col1, col2 = st.columns([6, 1])
        with col1:
            user_input = st.text_input(
                "msg", label_visibility="collapsed",
                placeholder=f"{info['name']}에게 무엇이든 물어보세요..."
            )
        with col2:
            sent = st.form_submit_button("전송 ➤", use_container_width=True)

    if sent and user_input.strip():
        add_message(active, "user", user_input)
        with st.spinner(f"{info['name']} 응답 중..."):
            reply = st.session_state.team.get_agent(active).think(user_input)
        add_message(active, "assistant", reply)
        st.rerun()

# ── TAB 2: 그룹 토론 ──────────────────────────────────
with tab2:
    st.markdown("### 🗣️ 그룹 토론")
    ca, cb = st.columns(2)
    with ca:
        topic_g = st.text_area("토론 주제",
            placeholder="예: 신규 기능 출시 전략을 어떻게 가져가야 할까요?", height=120)
    with cb:
        st.markdown("**참여 에이전트:**")
        selected = {k: st.checkbox(f"{v['emoji']} {v['name']} ({v['full']})",
                    value=True, key=f"g_{k}") for k, v in AGENTS.items()}
        rounds_g = st.slider("라운드 수", 1, 4, 2, key="rg")

    if st.button("🚀 토론 시작", use_container_width=True, key="btn_g"):
        chosen = [k for k, v in selected.items() if v]
        if not topic_g.strip():
            st.warning("주제를 입력해주세요!")
        elif len(chosen) < 2:
            st.warning("최소 2명 선택해주세요!")
        else:
            participants = [st.session_state.team.agents[k] for k in chosen]
            context = f"[주제]: {topic_g}\n[참여자]: {', '.join(a.name for a in participants)}\n\n"
            logs, prog = [], st.progress(0)
            total, turn = rounds_g * len(participants), 0

            for r in range(rounds_g):
                st.markdown(f"#### Round {r+1}")
                for agent in participants:
                    with st.spinner(f"{agent.name} 생각 중..."):
                        reply = agent.think(
                            f"당신의 도메인 관점에서 의견을 말해주세요: {topic_g}", context)
                    context += f"{agent.name}: {reply}\n\n"
                    akey = next(k for k, v in AGENTS.items() if v["name"] in agent.name)
                    render_chat_message("assistant", reply, akey)
                    logs.append({"type": f"그룹토론 R{r+1}", "speaker": agent.name, "message": reply})
                    turn += 1
                    prog.progress(turn / total)

            st.session_state.meeting_logs.extend(logs)
            st.success("✅ 토론 완료! 회의록 탭에서 확인하세요.")

# ── TAB 3: 타운홀 ─────────────────────────────────────
with tab3:
    st.markdown("### 🏛️ 전체 타운홀")
    st.markdown("PM 공지 → 전원 반응 → PM 최종 결정")
    announcement = st.text_area("타운홀 주제 / 공지 내용",
        placeholder="예: 다음 분기 목표로 MAU 50% 성장을 잡으려 합니다.", height=120)

    if st.button("🏛️ 타운홀 시작", use_container_width=True, key="btn_t"):
        if not announcement.strip():
            st.warning("주제를 입력해주세요!")
        else:
            team = st.session_state.team
            pm   = team.agents["pm"]
            others = {k: v for k, v in team.agents.items() if k != "pm"}
            logs = []

            st.markdown("#### 👑 PM 공지")
            with st.spinner("Alex (PM) 공지 작성 중..."):
                pm_msg = pm.think(f"팀 전체에게 다음 사안을 공지하고 의견을 구해주세요: {announcement}")
            render_chat_message("assistant", pm_msg, "pm")
            logs.append({"type": "타운홀-공지", "speaker": "Alex (PM)", "message": pm_msg})
            context = f"PM 공지: {pm_msg}\n\n"

            st.markdown("#### 💬 팀원 반응")
            for key, agent in others.items():
                with st.spinner(f"{agent.name} 응답 중..."):
                    reply = agent.think(
                        "PM의 공지에 대해 도메인 관점의 우려, 질문, 지지 의견을 말해주세요.", context)
                render_chat_message("assistant", reply, key)
                context += f"{agent.name}: {reply}\n\n"
                logs.append({"type": "타운홀-반응", "speaker": agent.name, "message": reply})

            st.markdown("#### ✅ PM 최종 결정")
            with st.spinner("Alex (PM) 최종 결정 중..."):
                final = pm.think(
                    "모든 팀원 의견을 들었습니다. 최종 결정과 액션 아이템을 선언해주세요.", context)
            render_chat_message("assistant", final, "pm")
            logs.append({"type": "타운홀-결정", "speaker": "Alex (PM)", "message": final})

            st.session_state.meeting_logs.extend(logs)
            st.success("✅ 타운홀 완료! 회의록 탭에서 확인하세요.")

# ── TAB 4: 회의록 ─────────────────────────────────────
with tab4:
    st.markdown("### 📋 전체 회의록")
    if not st.session_state.meeting_logs:
        st.markdown("""
        <div style="text-align:center;color:#444;padding:60px">
            <div style="font-size:3em">📋</div>
            <div style="margin-top:12px">아직 회의 기록이 없습니다</div>
            <div style="font-size:0.85em;color:#555;margin-top:6px">
                그룹 토론이나 타운홀을 진행하면 여기에 자동 저장됩니다
            </div>
        </div>""", unsafe_allow_html=True)
    else:
        c1, c2 = st.columns([8, 2])
        with c1:
            st.markdown(f"**총 {len(st.session_state.meeting_logs)}개 항목**")
        with c2:
            if st.button("🗑️ 삭제", use_container_width=True):
                st.session_state.meeting_logs = []
                st.rerun()
        st.markdown("---")
        for entry in st.session_state.meeting_logs:
            render_meeting_entry(entry)
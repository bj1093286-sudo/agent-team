from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from team.agent_team import AgentTeam

console = Console()

AGENT_MAP = {
    "1": "pm",       "2": "dev",
    "3": "designer", "4": "analyst", "5": "ops"
}
AGENT_NAMES = {
    "1": "PM (Alex)",
    "2": "Developer (Jordan)",
    "3": "Designer (Sam)",
    "4": "Data Analyst (Riley)",
    "5": "Ops Manager (Morgan)"
}

def show_agents():
    for k, v in AGENT_NAMES.items():
        console.print(f"  [cyan]{k}.[/cyan] {v}")

def main():
    console.print("""
[bold blue]
╔══════════════════════════════════════════════╗
║    🤖  AI AGENT TEAM SYSTEM — Groq Edition   ║
║    PM · Dev · Designer · Analyst · Ops       ║
╚══════════════════════════════════════════════╝
[/bold blue]""")

    team = AgentTeam()
    MENU = [
        "1:1 미팅",
        "그룹 토론",
        "전체 타운홀",
        "단독 태스크 위임",
        "특정 에이전트와 자유 채팅",
        "전체 메모리 초기화",
        "종료",
    ]

    while True:
        console.print("\n[bold white]─── MENU ───[/bold white]")
        for i, m in enumerate(MENU, 1):
            console.print(f"  [cyan]{i}.[/cyan] {m}")
        console.print()

        choice = Prompt.ask("선택", choices=[str(i) for i in range(1, 8)])

        if choice == "1":
            show_agents()
            a1 = Prompt.ask("첫 번째 에이전트 번호", choices=list(AGENT_MAP))
            a2 = Prompt.ask("두 번째 에이전트 번호", choices=list(AGENT_MAP))
            topic = Prompt.ask("토론 주제")
            rounds = IntPrompt.ask("라운드 수", default=3)
            team.one_on_one(AGENT_MAP[a1], AGENT_MAP[a2], topic, rounds)

        elif choice == "2":
            show_agents()
            raw = Prompt.ask("참여자 번호 (콤마 구분, 예: 1,2,3 / 전체=엔터)", default="all")
            keys = (
                None if raw.strip().lower() == "all"
                else [AGENT_MAP[k.strip()] for k in raw.split(",") if k.strip() in AGENT_MAP]
            )
            topic = Prompt.ask("토론 주제")
            rounds = IntPrompt.ask("라운드 수", default=2)
            team.group_discussion(topic, keys, rounds)

        elif choice == "3":
            topic = Prompt.ask("타운홀 주제 / 공지 내용")
            team.townhall(topic)

        elif choice == "4":
            show_agents()
            key = Prompt.ask("에이전트 번호", choices=list(AGENT_MAP))
            task = Prompt.ask("태스크 내용")
            team.assign_task(AGENT_MAP[key], task)

        elif choice == "5":
            show_agents()
            key = Prompt.ask("에이전트 번호", choices=list(AGENT_MAP))
            agent = team.get_agent(AGENT_MAP[key])
            console.print(f"\n[bold green]{agent.name}과 대화 시작. 'exit' 입력시 종료[/bold green]\n")
            while True:
                user_input = Prompt.ask("[bold white]나[/bold white]")
                if user_input.lower() == "exit":
                    break
                reply = agent.think(user_input)
                from utils.display import Display
                Display().agent_speak(agent.name, agent.role, reply)

        elif choice == "6":
            team.reset_all()

        elif choice == "7":
            console.print("\n[bold blue]👋 종료합니다. Goodbye![/bold blue]\n")
            break

if __name__ == "__main__":
    main()
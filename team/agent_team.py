from agents.pm_agent import PMAgent
from agents.developer_agent import DeveloperAgent
from agents.designer_agent import DesignerAgent
from agents.analyst_agent import AnalystAgent
from agents.ops_agent import OpsAgent
from utils.display import Display

class AgentTeam:
    def __init__(self):
        self.agents = {
            "pm":       PMAgent(),
            "dev":      DeveloperAgent(),
            "designer": DesignerAgent(),
            "analyst":  AnalystAgent(),
            "ops":      OpsAgent(),
        }
        self.display = Display()

    def get_agent(self, key: str):
        return self.agents.get(key)

    def one_on_one(self, a1_key: str, a2_key: str, topic: str, rounds: int = 3):
        a1, a2 = self.agents[a1_key], self.agents[a2_key]
        self.display.meeting_header(f"1:1 미팅: {a1.name} ↔ {a2.name}", topic)
        context = ""
        speaker, listener = a1, a2
        message = topic
        for _ in range(rounds * 2):
            reply = speaker.think(message, context)
            self.display.agent_speak(speaker.name, speaker.role, reply)
            context += f"\n{speaker.name}: {reply}"
            message = f"{speaker.name}이 말했습니다: '{reply}'\n당신의 생각은?"
            speaker, listener = listener, speaker

    def group_discussion(self, topic: str, agent_keys: list = None, rounds: int = 2):
        if agent_keys is None:
            agent_keys = list(self.agents.keys())
        participants = [self.agents[k] for k in agent_keys]
        self.display.meeting_header(f"그룹 토론 ({len(participants)}명)", topic)
        context = (
            f"[주제]: {topic}\n"
            f"[참여자]: {', '.join(a.name for a in participants)}\n\n"
        )
        for r in range(rounds):
            self.display.round_header(r + 1)
            for agent in participants:
                reply = agent.think(
                    f"당신의 도메인 관점에서 의견을 말해주세요: {topic}",
                    context
                )
                self.display.agent_speak(agent.name, agent.role, reply)
                context += f"{agent.name}: {reply}\n\n"

    def townhall(self, announcement: str):
        self.display.meeting_header("🏛️ 전체 타운홀 미팅", announcement)
        pm = self.agents["pm"]
        others = {k: v for k, v in self.agents.items() if k != "pm"}
        pm_msg = pm.think(
            f"팀 전체에게 다음 사안을 공지하고 의견을 구해주세요: {announcement}"
        )
        self.display.agent_speak(pm.name, pm.role, pm_msg, is_host=True)
        context = f"PM 공지: {pm_msg}\n\n"
        for agent in others.values():
            reply = agent.think(
                "PM의 공지에 대해 당신 도메인 관점의 우려사항, 질문, 지지 의견을 말해주세요.",
                context
            )
            self.display.agent_speak(agent.name, agent.role, reply)
            context += f"{agent.name}: {reply}\n\n"
        final = pm.think(
            "모든 팀원 의견을 들었습니다. 최종 결정과 다음 액션 아이템을 선언해주세요.",
            context
        )
        self.display.agent_speak(pm.name, pm.role, final, is_host=True, is_final=True)

    def assign_task(self, agent_key: str, task: str):
        agent = self.agents[agent_key]
        self.display.task_header(agent.name, task)
        result = agent.think(task)
        self.display.agent_speak(agent.name, agent.role, result)
        return result

    def reset_all(self):
        for a in self.agents.values():
            a.reset_memory()
        self.display.system_message("✅ 전체 에이전트 메모리 초기화 완료")
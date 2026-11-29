from typing import TypedDict


class AgentState(TypedDict):
    owner_id: int
    thread_id: str

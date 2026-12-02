from langgraph.constants import START
from langgraph.graph import StateGraph

from apps.ai_workflows.service.workflows.scenario_create.nodes import Nodes, generate_markers
from apps.ai_workflows.service.workflows.scenario_create.schemas import AgentState

create_scenario_workflow = StateGraph(AgentState)

create_scenario_workflow.add_node(Nodes.GENERATE_MARKERS, generate_markers)

create_scenario_workflow.add_edge(START, Nodes.GENERATE_MARKERS)

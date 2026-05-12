from typing import TypedDict

from langgraph.graph import (
    StateGraph
)

from agents.planner_agent import (
    planner_agent
)

from agents.retrieval_agent import (
    retrieval_agent
)

from agents.analysis_agent import (
    analysis_agent
)

from agents.validation_agent import (
    validation_agent
)

from agents.report_agent import (
    report_agent
)


class ResearchState(TypedDict):

    query: str
    plan: str
    context: str
    analysis: str
    validation: str
    report: str
    response_type: str
    collection_name: str


def planner_node(state):

    plan = planner_agent(
        state["query"]
    )

    return {
        "plan": plan
    }


def retrieval_node(state):

    context = retrieval_agent(
        state["query"],
        state["collection_name"]
    )

    return {
        "context": context
    }


def analysis_node(state):

    analysis = analysis_agent(
        state["query"],
        state["context"]
    )

    return {
        "analysis": analysis
    }


def validation_node(state):

    validation = validation_agent(
        state["analysis"],
        state["context"]
    )

    return {
        "validation": validation
    }


def report_node(state):

    report = report_agent(
        state["analysis"],
        state["response_type"]
    )

    return {
        "report": report
    }


workflow = StateGraph(
    ResearchState
)

workflow.add_node(
    "planner",
    planner_node
)

workflow.add_node(
    "retrieval",
    retrieval_node
)

workflow.add_node(
    "analysis",
    analysis_node
)

workflow.add_node(
    "validation",
    validation_node
)

workflow.add_node(
    "report",
    report_node
)

workflow.set_entry_point(
    "planner"
)

workflow.add_edge(
    "planner",
    "retrieval"
)

workflow.add_edge(
    "retrieval",
    "analysis"
)

workflow.add_edge(
    "analysis",
    "validation"
)

workflow.add_edge(
    "validation",
    "report"
)

app = workflow.compile()
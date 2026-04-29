from dataclasses import dataclass
from typing import List


@dataclass
class Task:
    name: str
    owner: str
    status: str = "pending"
    note: str = ""


class DemoAgentWorkflow:
    """A tiny simulation of multi-agent software delivery."""

    def __init__(self) -> None:
        self.tasks: List[Task] = []

    def analyze_requirement(self, requirement: str) -> None:
        print(f"[Main Agent] Requirement: {requirement}")
        self.tasks = [
            Task("Break down requirement", "Planner Agent"),
            Task("Generate implementation draft", "Coder Agent"),
            Task("Create test checklist", "QA Agent"),
            Task("Prepare delivery summary", "Reporter Agent"),
        ]
        self._complete("Break down requirement", "Split into 4 executable steps.")

    def run_pipeline(self) -> None:
        self._complete(
            "Generate implementation draft",
            "Provided baseline code and edge-case notes.",
        )
        self._complete(
            "Create test checklist",
            "Prepared smoke tests for core flow.",
        )
        self._complete(
            "Prepare delivery summary",
            "Drafted release notes and risk reminders.",
        )

    def report(self) -> None:
        print("\n=== Workflow Result ===")
        done = 0
        for task in self.tasks:
            marker = "OK" if task.status == "done" else "--"
            if task.status == "done":
                done += 1
            print(f"{marker} | {task.owner:14} | {task.name}")
            print(f"     note: {task.note}")
        print(f"\nCompleted {done}/{len(self.tasks)} tasks.")
        print("Outcome: requirement reached 'ready for review' state.")

    def _complete(self, task_name: str, note: str) -> None:
        for task in self.tasks:
            if task.name == task_name:
                task.status = "done"
                task.note = note
                print(f"[{task.owner}] done -> {task.name}")
                return
        raise ValueError(f"Task not found: {task_name}")


def main() -> None:
    print("Agent Collaboration Demo")
    print("-" * 24)
    workflow = DemoAgentWorkflow()
    workflow.analyze_requirement("Build a small GitHub demo project for application")
    workflow.run_pipeline()
    workflow.report()


if __name__ == "__main__":
    main()

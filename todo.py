from dataclasses import dataclass, field
from datetime import datetime


def _now_str():
    """현재 시각을 'YYYY-MM-DD HH:MM:SS' 형태의 문자열로 반환합니다."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@dataclass
class Task:
    """할일 하나를 나타냅니다."""
    name: str
    done: bool = False
    created_at: str = field(default_factory=_now_str)


def add_task(tasks, task_name):
    """tasks 리스트에 새 Task를 추가하고 리스트를 반환합니다."""
    tasks.append(Task(name=task_name))
    return tasks


def format_task(index, task):
    """'1. [ ] 할일이름' 또는 '1. [x] 할일이름' 형태의 문자열을 반환합니다."""
    mark = "x" if task.done else " "
    return f"{index}. [{mark}] {task.name}"


def main():
    tasks = []
    add_task(tasks, "Branch 장보기")
    add_task(tasks, "Branch 운동하기")
    add_task(tasks, "Branch 독서하기")

    tasks[0].done = True  # 완료 표시 예시

    for i, task in enumerate(tasks, start=1):
        print(format_task(i, task))


if __name__ == "__main__":
    main()

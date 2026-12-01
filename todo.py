def add_task(tasks, task_name):
    """tasks 리스트에 새 할일을 추가하고 리스트를 반환합니다."""
    tasks.append(task_name)
    return tasks


def format_task(index, task_name):
    """'1. 할일이름' 형태의 문자열을 반환합니다."""
    return f"{index}. {task_name}"

"""
if __name__ == "__main__":
    tasks = []
    add_task(tasks, "장보기")
    add_task(tasks, "운동하기")
    add_task(tasks, "영화보기")

    for i, name in enumerate(tasks, start=1):
        print(format_task(i, name))
"""
def main(): 
    tasks = []
    add_task(tasks, "장보기")
    add_task(tasks, "운동하기")
    add_task(tasks, "독서하기")

    for i, name in enumerate(tasks, start=1):
        print(format_task(i, name))


if __name__ == "__main__":
    main()


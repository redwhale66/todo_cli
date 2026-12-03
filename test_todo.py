import unittest
from datetime import datetime

from todo import Task, add_task, format_task


class TestAddTask(unittest.TestCase):
    """add_task 함수 테스트"""

    # --- 정상 동작 ---

    def test_빈_리스트에_추가하면_길이가_1이_된다(self):
        tasks = []
        add_task(tasks, "장보기")
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].name, "장보기")

    def test_새_Task의_done_기본값은_False(self):
        tasks = add_task([], "장보기")
        self.assertIs(tasks[0].done, False)

    def test_새_Task의_created_at은_지정된_형식이다(self):
        tasks = add_task([], "장보기")
        # 형식이 맞지 않으면 ValueError가 발생한다
        parsed = datetime.strptime(tasks[0].created_at, "%Y-%m-%d %H:%M:%S")
        self.assertIsInstance(parsed, datetime)

    def test_여러_번_추가하면_추가한_순서가_유지된다(self):
        tasks = []
        for name in ["장보기", "운동하기", "독서하기"]:
            add_task(tasks, name)
        self.assertEqual([t.name for t in tasks], ["장보기", "운동하기", "독서하기"])

    def test_반환값은_전달한_리스트와_동일한_객체다(self):
        tasks = []
        result = add_task(tasks, "장보기")
        self.assertIs(result, tasks)

    def test_기존_항목은_추가_후에도_변하지_않는다(self):
        first = Task(name="기존 할일", done=True, created_at="2026-01-01 00:00:00")
        tasks = [first]
        add_task(tasks, "새 할일")
        self.assertEqual(len(tasks), 2)
        self.assertIs(tasks[0], first)
        self.assertEqual(first.name, "기존 할일")
        self.assertTrue(first.done)
        self.assertEqual(first.created_at, "2026-01-01 00:00:00")

    # --- 경계 및 특수 입력 (현재 동작을 고정) ---

    def test_빈_문자열도_그대로_추가된다(self):
        tasks = add_task([], "")
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].name, "")

    def test_공백만_있는_문자열은_가공_없이_저장된다(self):
        tasks = add_task([], "   ")
        self.assertEqual(tasks[0].name, "   ")

    def test_앞뒤_공백은_제거되지_않는다(self):
        tasks = add_task([], "  장보기  ")
        self.assertEqual(tasks[0].name, "  장보기  ")

    def test_한글_이모지_긴_문자열이_그대로_저장된다(self):
        long_name = "가" * 1000
        for name in ["장보기", "운동하기 🏃", long_name]:
            with self.subTest(name=name[:10]):
                tasks = add_task([], name)
                self.assertEqual(tasks[0].name, name)

    def test_같은_이름을_두_번_추가하면_별개의_Task가_된다(self):
        tasks = []
        add_task(tasks, "장보기")
        add_task(tasks, "장보기")
        self.assertEqual(len(tasks), 2)
        self.assertIsNot(tasks[0], tasks[1])

    # --- 독립성 ---

    def test_Task마다_created_at이_인스턴스별로_생성된다(self):
        # default_factory가 호출 시점마다 실행되는지 확인한다.
        # 시각 자체의 차이에 의존하지 않도록 직접 값을 바꿔 독립성을 검증한다.
        tasks = []
        add_task(tasks, "A")
        add_task(tasks, "B")
        tasks[0].created_at = "2000-01-01 00:00:00"
        self.assertNotEqual(tasks[1].created_at, "2000-01-01 00:00:00")

    def test_done_변경이_다른_Task에_영향을_주지_않는다(self):
        tasks = []
        add_task(tasks, "A")
        add_task(tasks, "B")
        tasks[0].done = True
        self.assertTrue(tasks[0].done)
        self.assertFalse(tasks[1].done)


class TestFormatTask(unittest.TestCase):
    """format_task 함수 테스트"""

    # --- 정상 동작 ---

    def test_미완료_할일_형식(self):
        task = Task(name="장보기", done=False)
        self.assertEqual(format_task(1, task), "1. [ ] 장보기")

    def test_완료_할일_형식(self):
        task = Task(name="장보기", done=True)
        self.assertEqual(format_task(1, task), "1. [x] 장보기")

    def test_인덱스가_출력에_반영된다(self):
        task = Task(name="장보기")
        for index in [1, 2, 10, 100]:
            with self.subTest(index=index):
                self.assertEqual(format_task(index, task), f"{index}. [ ] 장보기")

    def test_한글_이름이_깨지지_않는다(self):
        task = Task(name="독서하기 📚", done=True)
        self.assertEqual(format_task(3, task), "3. [x] 독서하기 📚")

    # --- 경계 및 특수 입력 (현재 동작을 고정) ---

    def test_이름이_빈_문자열이면_끝에_공백이_남는다(self):
        task = Task(name="")
        self.assertEqual(format_task(1, task), "1. [ ] ")

    def test_인덱스_0과_음수도_검증_없이_출력된다(self):
        task = Task(name="장보기")
        self.assertEqual(format_task(0, task), "0. [ ] 장보기")
        self.assertEqual(format_task(-1, task), "-1. [ ] 장보기")

    def test_줄바꿈과_특수문자도_가공_없이_출력된다(self):
        task = Task(name="a\nb [x] %s {0}")
        self.assertEqual(format_task(1, task), "1. [ ] a\nb [x] %s {0}")

    def test_created_at은_출력에_영향을_주지_않는다(self):
        t1 = Task(name="장보기", created_at="2000-01-01 00:00:00")
        t2 = Task(name="장보기", created_at="2099-12-31 23:59:59")
        self.assertEqual(format_task(1, t1), format_task(1, t2))
        self.assertNotIn("2000", format_task(1, t1))

    # --- 연동 ---

    def test_add_task로_만든_Task를_format_task에_넘길_수_있다(self):
        tasks = add_task([], "운동하기")
        self.assertEqual(format_task(1, tasks[0]), "1. [ ] 운동하기")

    def test_done을_바꾸면_출력의_표시가_바뀐다(self):
        tasks = add_task([], "장보기")
        self.assertEqual(format_task(1, tasks[0]), "1. [ ] 장보기")
        tasks[0].done = True
        self.assertEqual(format_task(1, tasks[0]), "1. [x] 장보기")


if __name__ == "__main__":
    unittest.main()

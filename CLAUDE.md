# todo_cli

Python으로 만드는 할일 관리 CLI 프로젝트입니다.

## 프로젝트 구조

```
todo_cli/
├── todo.py        # 메인 모듈 (Task, add_task, format_task, main)
├── test_todo.py   # unittest 기반 테스트
└── CLAUDE.md
```

## todo.py 구성

- `Task` (dataclass): `name: str`, `done: bool = False`, `created_at: str` (생성 시각 문자열)
- `add_task`: 새 할일을 `Task`로 만들어 추가
- `format_task`: `Task`를 출력용 문자열로 변환
- `main`: CLI 진입점

## 명령어

```bash
# 실행
python todo.py

# 테스트 실행
python -m unittest test_todo.py
```

## 코딩 규칙

1. 코딩 규칙: 타입 힌트 필수, 함수마다 docstring 작성
2. 커밋 메시지: '동사: 내용' 형식 (예: add: 할일 완료 기능 추가)
3. 주의사항: tasks.json 파일은 데이터 파일이므로 코드 변경 시 삭제하지 말 것

## 작업 시 유의사항

- `add_task`, `format_task`를 수정하면 `test_todo.py`의 관련 테스트도 함께 수정한다.
- 변경 후에는 `python -m unittest test_todo.py`로 통과 여부를 확인한다.
- 사용자와의 대화와 커밋 메시지는 한국어로 한다.

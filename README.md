# 파워업 한국어 (powerup-kr)

Claude Code 빌트인 `/powerup`의 한국어 버전. 핵심 기능 10가지를 인터랙티브 레슨으로 배울 수 있어요.

---

## 설치

두 곳에 파일을 복사하면 됩니다:

```bash
# 1. 커맨드 파일 → 프로젝트의 .claude/commands/ (또는 ~/.claude/commands/)
cp .claude/commands/powerup-kr.md <프로젝트>/.claude/commands/

# 2. 데이터 파일 → ~/.claude/powerup-kr/
mkdir -p ~/.claude/powerup-kr
cp data/lessons.md ~/.claude/powerup-kr/
cp data/progress.py ~/.claude/powerup-kr/
```

Claude Code를 재시작하면 `/powerup-kr`을 사용할 수 있어요.

---

## 사용법

```
/powerup-kr          # 레슨 메뉴 열기
/powerup-kr 완료     # 실습 중인 레슨 완료 체크
/powerup-kr 초기화   # 진행률 리셋
```

### 흐름

1. `/powerup-kr` → 메뉴에서 레슨 선택
2. 레슨 내용 읽기 (설명 + 예시 + 팁)
3. 실습하기 (자유롭게 해당 기능을 써보세요)
4. `/powerup-kr 완료` → 완료 체크 + 메뉴로 복귀

---

## 10개 레슨

| # | 레슨 | 핵심 키워드 |
|---|------|------------|
| 1 | 코드베이스와 대화하기 | `@` 파일 참조, 라인 번호 |
| 2 | 모드로 조종하기 | Shift+Tab, plan, auto, bypass |
| 3 | 뭐든지 되돌리기 | `/rewind`, Esc-Esc |
| 4 | 백그라운드 실행 | tasks, `/tasks`, Ctrl+B |
| 5 | 나만의 규칙 가르치기 | CLAUDE.md, `/memory` |
| 6 | 도구로 확장하기 | MCP, `/mcp` |
| 7 | 워크플로우 자동화 | skills, hooks |
| 8 | 나를 복제하기 | subagents, `/agents` |
| 9 | 어디서든 코딩하기 | `/remote-control`, `/teleport` |
| 10 | 모델 조절하기 | `/model`, `/effort` |

---

## 파일 구조

```
powerup-kr/
├── README.md
├── .claude/
│   └── commands/
│       └── powerup-kr.md      # /powerup-kr 커맨드 (이걸 복사)
└── data/
    ├── lessons.md              # 10개 레슨 콘텐츠
    └── progress.py             # 진행률 관리 스크립트
```

설치 후 사용자 환경:
```
~/.claude/powerup-kr/
├── lessons.md          # 레슨 콘텐츠
├── progress.py         # 진행률 스크립트
└── progress.json       # 자동 생성 (진행률 데이터)
```

---

## 참고

- 빌트인 `/powerup`의 TUI 애니메이션은 스킬로 재현할 수 없어서, 텍스트 + AskUserQuestion 기반으로 동작합니다
- Claude Code v2.1.90 이상 기준
- 레슨 콘텐츠는 원본 `/powerup`을 참고하되 한국어 사용자에 맞게 재구성했습니다

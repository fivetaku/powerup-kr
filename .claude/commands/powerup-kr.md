# /powerup-kr Command

Claude Code 핵심 기능 10가지를 한국어 인터랙티브 레슨으로 배우는 파워업.

인수를 파싱해서 동작을 결정한다:

| 인수 | 동작 |
|------|------|
| (없음) | 메뉴 표시 |
| `완료` | 현재 실습 중인 레슨을 완료 처리하고 메뉴 표시 |
| `초기화` | 진행률 리셋 후 메뉴 표시 |

---

## 실행

### 인수: "완료"

1. `python3 ~/.claude/powerup-kr/progress.py complete` 실행 (current 레슨을 완료 처리)
2. 결과 JSON을 파싱하여 "레슨 N을 완료했어요! (M/10)" 출력
3. 메뉴 표시 (아래 "메뉴 표시" 섹션) 실행

### 인수: "초기화"

1. `python3 ~/.claude/powerup-kr/progress.py reset` 실행
2. "진행률을 초기화했어요. 0/10에서 다시 시작합니다!" 출력
3. 메뉴 표시 실행

### 인수 없음 (기본)

메뉴 표시 실행.

---

## 메뉴 표시

1. `python3 ~/.claude/powerup-kr/progress.py load` 실행하여 진행률 로드
2. 진행률을 텍스트로 출력:

```
파워업 {완료수}/10 완료 ■■■■□□□□□□

하나씩 읽고, 실습하고, 완료 체크하세요.
```

진행 바: 완료 비율에 맞게 ■(완료)와 □(미완료). 10/10 시 축하 메시지.

3. **EXECUTE:** AskUserQuestion 도구를 즉시 호출한다. 완료된 레슨은 ✅, 미완료는 ○.

**첫 페이지:**
```json
{
  "questions": [{
    "question": "어떤 레슨을 볼까요?",
    "header": "파워업",
    "options": [
      {"label": "{상태} 1. 코드베이스와 대화하기", "description": "@ 파일 참조, 라인 번호로 코드를 직접 가리키세요"},
      {"label": "{상태} 2. 모드로 조종하기", "description": "Shift+Tab으로 plan/auto/bypass 모드 전환"},
      {"label": "{상태} 3. 뭐든지 되돌리기", "description": "/rewind로 대화와 코드를 이전 시점으로 되돌리기"},
      {"label": "다음 페이지 →", "description": "레슨 4-6 보기"}
    ],
    "multiSelect": false
  }]
}
```

**두 번째 페이지:**
```json
{
  "questions": [{
    "question": "어떤 레슨을 볼까요?",
    "header": "파워업",
    "options": [
      {"label": "{상태} 4. 백그라운드 실행", "description": "Ctrl+B로 작업을 백그라운드로 보내기"},
      {"label": "{상태} 5. 나만의 규칙 가르치기", "description": "CLAUDE.md에 프로젝트 규칙 적기"},
      {"label": "{상태} 6. 도구로 확장하기", "description": "MCP 서버로 외부 서비스 연결"},
      {"label": "다음 페이지 →", "description": "레슨 7-10 보기"}
    ],
    "multiSelect": false
  }]
}
```

**세 번째 페이지:**
```json
{
  "questions": [{
    "question": "어떤 레슨을 볼까요?",
    "header": "파워업",
    "options": [
      {"label": "{상태} 7. 워크플로우 자동화", "description": "스킬과 hooks로 반복 작업 자동화"},
      {"label": "{상태} 8. 나를 복제하기", "description": "서브에이전트로 병렬 실행"},
      {"label": "{상태} 9. 어디서든 코딩하기", "description": "/remote-control로 원격 제어"},
      {"label": "{상태} 10. 모델 조절하기", "description": "/effort와 /model로 성능 튜닝"}
    ],
    "multiSelect": false
  }]
}
```

---

## 레슨 표시

사용자가 레슨을 선택하면:

1. `python3 ~/.claude/powerup-kr/progress.py set-current {N}` 실행하여 현재 레슨 저장
2. `~/.claude/powerup-kr/lessons.md`를 Read로 읽어서 해당 레슨 섹션을 찾는다
3. 레슨 콘텐츠를 텍스트로 출력:

```
━━━ 레슨 N: {제목} ━━━

{설명}

📋 예시:
{데모 예시}

💡 팁:
{팁 목록}

━━━━━━━━━━━━━━━━━━━━

🎯 실습: {실습 내용}

실습이 끝나면 `/powerup-kr:완료`를 입력하세요.
```

4. **여기서 멈춘다.** AskUserQuestion을 호출하지 않는다. 사용자가 자유롭게 실습한다.
5. 사용자가 `/powerup-kr 완료`를 입력하면 → 위의 "인수: 완료" 흐름이 실행된다.

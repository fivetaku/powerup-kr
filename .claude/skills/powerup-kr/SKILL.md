---
name: powerup-kr
description: This skill should be used when the user asks to "파워업", "powerup-kr", "클로드 코드 배우기", "클코 튜토리얼", "레슨 시작", "파워업 시작", "기능 배우기", "powerup korean". Claude Code 핵심 기능 10가지를 한국어 인터랙티브 레슨으로 가르치는 스킬. 빌트인 /powerup의 한국어 버전으로, 진행률 추적 포함.
---

# 파워업 한국어

> Claude Code 핵심 기능 10가지를 한국어 인터랙티브 레슨으로 배워요. 하나씩 읽고, 실습하고, 완료 체크하세요.

## WHEN TRIGGERED - EXECUTE IMMEDIATELY

이 문서는 실행 지시서다. 즉시 Step 1부터 실행한다.
모든 질문은 AskUserQuestion 도구 호출로만 진행한다.

## Step 1: 진행률 로드

```bash
python3 ~/.claude/powerup-kr/progress.py load
```

결과 JSON에서 `completed` 배열을 파싱한다.
스크립트가 없으면 completed를 빈 배열로 간주한다.

## Step 2: 메인 메뉴

진행률을 텍스트로 출력:

```
파워업 {완료수}/10 완료 ■■■■□□□□□□

하나씩 읽고, 실습하고, 완료 체크하세요.
```

**EXECUTE:** AskUserQuestion 도구를 즉시 호출한다. 완료된 레슨은 ✅, 미완료는 ○.
AskUserQuestion은 최대 4개 옵션이므로 페이지를 나눈다.

**첫 페이지 (레슨 1-3 + 다음):**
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

**두 번째 페이지 (레슨 4-6 + 다음):**
- 4. 백그라운드 실행 / 5. 나만의 규칙 가르치기 / 6. 도구로 확장하기 / 다음 페이지 →

**세 번째 페이지 (레슨 7-10):**
- 7. 워크플로우 자동화 / 8. 나를 복제하기 / 9. 어디서든 코딩하기 / 10. 모델 조절하기

## Step 3: 레슨 표시

1. `python3 ~/.claude/powerup-kr/progress.py set-current {N}` 실행
2. `~/.claude/powerup-kr/lessons.md`를 Read로 읽어서 해당 레슨 섹션 출력:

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

3. **여기서 멈춘다.** 사용자가 자유롭게 실습한다.

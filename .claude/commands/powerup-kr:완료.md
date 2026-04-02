# /powerup-kr:완료 Command

현재 실습 중인 파워업 레슨을 완료 처리한다.

## 실행

1. `python3 ~/.claude/powerup-kr/progress.py complete` 실행
2. 결과 JSON을 파싱하여 완료된 레슨 번호와 진행률을 출력:

```
✅ 레슨 {N}을 완료했어요! ({완료수}/10)
```

완료 처리할 레슨이 없으면 (current가 0이면):
```
실습 중인 레슨이 없어요. `/powerup-kr`로 레슨을 먼저 선택하세요.
```

3. 완료 후 `/powerup-kr` 메뉴를 자동으로 다시 표시하지 않는다. 사용자가 직접 `/powerup-kr`을 입력하도록 안내한다.

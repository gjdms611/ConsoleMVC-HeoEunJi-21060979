# CLAUDE.md

이 레포(`ConsoleMVC-HeoEunJi-21060979`) 작업 규칙.

## 목적
미션2 본프로젝트(SampleOrderSystem) 전, Model/Controller/View 패키지 분리와 역할 분리 원칙을 검증하는 PoC. `REQUIREMENTS.md` 참고.

## 스택
- Python 3, 표준 라이브러리만 사용(외부 의존성 없음)
- 실행: `python main.py`

## 구조
```
model/       # 데이터/비즈니스 로직. 콘솔 입출력 금지
controller/  # 입력에 따른 흐름 제어(어떤 model 호출, 어떤 view 호출). 비즈니스 로직/직접 print 금지
view/        # 콘솔 입출력(input/print)만 담당. 비즈니스 로직 금지
main.py      # 진입점
```

## 역할 분리 원칙 (엄수)
- View: input()/print()만. 계산이나 상태 변경 없음.
- Controller: model과 view를 연결하는 흐름 제어만. 직접 print/input 호출 금지.
- Model: 데이터/로직만. print/input 호출 금지.

## 금지 사항
- 미션2 본프로젝트(SampleOrderSystem) 실제 도메인(시료/주문) 코드 포함 금지
- 실제 도메인 로직 불필요 — 더미/최소 기능으로 구조만 검증

# 파이썬 의사 결정 (Python Decision Making)

의사 결정 구조는 프로그래머가 코드를 실행하기 전에 평가될 하나 이상의 조건을 지정하고, 조건이 참(`True`)으로 결정될 경우 실행될 문장과 조건이 거짓(`False`)으로 결정될 경우 실행될 문장을 정의하는 방식입니다.

---

## 1. 개요 (Overview)

파이썬은 0이 아닌 값과 null이 아닌 값을 `True`로 간주하고, 0 또는 null 값을 `False`로 간주합니다. 의사 결정 구조는 다음과 같은 흐름을 가집니다.

1.  **조건 평가:** 주어진 표현식이 참인지 거짓인지 판단합니다.
2.  **분기 실행:** 평가 결과에 따라 서로 다른 코드 블록을 실행합니다.

---

## 2. 의사 결정 문장의 종류

파이썬은 다음과 같은 의사 결정 문장을 제공합니다.

| 문장 | 설명 |
| :--- | :--- |
| **if 문** | 논리 표현식과 그 뒤에 오는 하나 이상의 문장으로 구성됩니다. |
| **if...else 문** | 조건이 거짓일 때 실행될 선택적 코드를 포함합니다. |
| **if...elif...else 문** | 여러 개의 조건을 순차적으로 테스트할 때 사용합니다. |
| **중첩(Nested) if 문** | `if` 또는 `else if` 문 안에 또 다른 `if` 또는 `else if` 문을 사용합니다. |

---

## 3. 상세 구문 및 예제

### ① if 문
가장 단순한 형태의 결정 구조입니다. 조건이 참일 때만 블록 내의 코드가 실행됩니다.

```python
var1 = 100
if var1:
   print("1 - 참인 값을 가지고 있습니다.")
   print(var1)
```

### ② if...else 문
조건이 참일 때와 거짓일 때 각각 수행할 작업을 나눌 수 있습니다.

```python
amount = int(input("금액을 입력하세요: "))
if amount < 1000:
   discount = amount * 0.05
   print("할인 금액:", discount)
else:
   discount = amount * 0.10
   print("할인 금액:", discount)
```

### ③ if...elif...else 문
여러 개의 상호 배타적인 조건을 체크할 때 사용합니다. `elif`는 "else if"의 줄임말입니다.

```python
amount = int(input("금액을 입력하세요: "))
if amount < 1000:
   discount = amount * 0.05
elif amount < 5000:
   discount = amount * 0.10
else:
   discount = amount * 0.15

print("최종 할인 금액:", discount)
```

### ④ 중첩(Nested) if 문
하나의 조건문 내부에 또 다른 조건문을 배치하여 복잡한 논리를 처리합니다.

```python
num = int(input("숫자를 입력하세요: "))
if num % 2 == 0:
   if num % 3 == 0:
      print("2와 3으로 모두 나누어집니다.")
   else:
      print("2로는 나누어지지만 3으로는 나누어지지 않습니다.")
else:
   print("홀수입니다.")
```

---

## 4. 단축 스위트 (Single Statement Suites)

`if` 문의 실행 코드가 단 한 줄인 경우, 콜론(`:`)과 같은 줄에 작성할 수 있습니다.

```python
var = 100
if (var == 100): print("변수의 값은 100입니다.")
```

---

## 5. 요약 (Summary)

* 파이썬은 들여쓰기(Indentation)를 통해 조건문의 범위를 구분합니다.
* **if:** 단일 조건 체크
* **else:** 조건이 맞지 않는 모든 나머지 경우
* **elif:** 추가적인 대안 조건 제시
* 모든 조건문 끝에는 콜론(`:`)을 잊지 말아야 합니다.

---
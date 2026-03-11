# 파이썬 가상 환경 (Python Virtual Environment)

이 가이드는 파이썬 가상 환경의 개념, 필요성, 생성 및 관리 방법 등 TutorialsPoint의 강의 전체 내용을 상세히 다룹니다.

---

## 1. 가상 환경이란 무엇인가? (What is a Virtual Environment?)

파이썬 가상 환경은 특정 파이썬 인터프리터, 소프트웨어 라이브러리 및 바이너리를 시스템 전체 환경으로부터 격리하여 포함하는 디렉토리입니다.

### 주요 특징
*   **일회성 (Disposable):** 언제든 생성하고 쉽게 삭제할 수 있습니다.
*   **격리성 (Isolated):** 가상 환경 내에 설치된 패키지는 다른 가상 환경이나 시스템 파이썬 환경에 영향을 주지 않습니다.
*   **비이동성 (Non-portable):** 특정 경로에 종속되어 생성되므로, 생성된 환경을 다른 위치로 복제하거나 이동하여 사용하는 것은 권장되지 않습니다.

---

## 2. 가상 환경이 필요한 이유 (Why Use Virtual Environment?)

파이썬 환경은 기본적으로 시스템 전체에서 전역적으로 관리됩니다. 하지만 여러 프로젝트를 병행할 경우 다음과 같은 **버전 충돌** 문제가 발생합니다.

### 시나리오 예시
*   **애플리케이션 1:** `somelib v1.0` 필요
*   **애플리케이션 2:** `somelib v2.0` 필요

만약 시스템 전역에 `v2.0`을 설치하면 `v1.0`을 필요로 하는 **애플리케이션 1**이 정상적으로 작동하지 않게 됩니다. 가상 환경은 각 애플리케이션마다 독립된 '방'을 만들어주어 각기 다른 버전의 라이브러리를 안전하게 사용할 수 있게 합니다.

---

## 3. 가상 환경 생성 (Creating a Virtual Environment)

파이썬 3.3 버전부터는 표준 라이브러리에 `venv` 모듈이 기본 포함되어 있어 별도의 설치 없이 가상 환경을 만들 수 있습니다.

### 생성 절차 (Windows/Linux/macOS 공통)

1.  **프로젝트 디렉토리 생성 및 이동:**
    ```bash
    mkdir myapp
    cd myapp
    ```

2.  **가상 환경 생성 명령어:**
    가상 환경의 이름은 보통 `venv` 또는 `.venv`로 지정합니다.
    ```bash
    # python -m venv <환경이름>
    python -m venv myvenv
    ```

### 가상 환경의 내부 구조
명령어를 실행하면 `myvenv`라는 이름의 폴더가 생성되며 내부에는 다음 요소들이 포함됩니다.
*   **pyvenv.cfg:** 가상 환경의 설정 파일.
*   **Include:** C 언어 헤더 파일 등이 포함되는 디렉토리.
*   **Lib:** 설치되는 외부 패키지들이 저장되는 디렉토리.
*   **Scripts (Windows) / bin (Linux/macOS):** 파이썬 인터프리터 복사본과 활성화 스크립트가 포함된 디렉토리.

---

## 4. 가상 환경 활성화 (Activating the Virtual Environment)

가상 환경을 사용하려면 먼저 해당 환경을 **활성화**해야 합니다. 활성화되면 해당 터미널 세션은 가상 환경 내의 파이썬 인터프리터를 우선적으로 참조하게 됩니다.

### 운영체제별 활성화 명령어

| 운영체제 | 터미널 종류 | 명령어 |
| :--- | :--- | :--- |
| **Windows** | Command Prompt | `myvenv\Scripts\activate` |
| **Windows** | PowerShell | `.\myvenv\Scripts\Activate.ps1` |
| **Linux / macOS** | bash / zsh | `source myvenv/bin/activate` |

> **참고:** 활성화가 성공하면 명령 프롬프트 왼쪽에 `(myvenv)`와 같이 가상 환경 이름이 표시됩니다.

---

## 5. 가상 환경 작동 확인 (Verifying the Virtual Environment)

현재 가상 환경이 정상적으로 작동하는지 확인하려면 파이썬의 `sys.path`를 확인하면 됩니다.

```python
import sys

# 설치 경로 및 참조 경로 출력
for path in sys.path:
    print(path)
```

**결과 확인:** 출력되는 경로 리스트 중에 사용자가 생성한 `myvenv` 폴더 경로가 포함되어 있다면 가상 환경이 성공적으로 적용된 것입니다.

---

## 6. 가상 환경 비활성화 및 삭제 (Deactivating & Removing)

### 비활성화 (Deactivate)
작업이 끝난 후 시스템 전역 환경으로 돌아가려면 다음 명령어를 입력합니다.
```bash
deactivate
```

### 삭제 (Remove)
가상 환경은 단순히 해당 디렉토리를 삭제하는 것만으로 완전히 제거할 수 있습니다.
*   **Windows:** `rmdir /s myvenv`
*   **Linux/macOS:** `rm -rf myvenv`

---

## 7. 요약 (Conclusion)

*   `venv` 모듈은 프로젝트별 독립된 파이썬 환경을 제공합니다.
*   이를 통해 패키지 버전 충돌을 방지하고 환경을 깔끔하게 유지할 수 있습니다.
*   활성화 시 해당 환경의 `pip`와 `python`을 사용하게 되며, 비활성화 시 다시 시스템 환경으로 복구됩니다.
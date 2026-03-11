```
1. 주요 내용 요약
파이썬 가상 환경이란?

격리된 환경: 특정 프로젝트를 위해 파이썬 인터프리터, 라이브러리, 스크립트 등을 독립적으로 모아놓은 디렉토리입니다.

의존성 관리: 프로젝트마다 필요한 라이브러리 버전이 다를 때 발생하는 충돌을 방지합니다. (예: 프로젝트 A는 라이브러리 v1.0, 프로젝트 B는 v2.0이 필요할 때 유용)

독립성: 시스템 전역에 설치된 파이썬 환경에 영향을 주지 않고 자유롭게 패키지를 설치하거나 삭제할 수 있습니다.

주요 특징:

venv 모듈을 사용하여 생성합니다.

생성된 환경은 복사하거나 이동하는 것보다 새로 생성하는 것이 권장됩니다.

활성화(Activate)하면 해당 환경 내의 파이썬과 pip을 사용하게 됩니다.

2. 단계별 사용 예제
Windows와 macOS/Linux 환경에서 가상 환경을 만들고 사용하는 방법입니다.

① 가상 환경 생성 (Terminal 또는 CMD)
프로젝트 폴더로 이동한 뒤, venv 모듈을 실행하여 myenv라는 이름의 가상 환경을 만듭니다.


# 프로젝트 폴더 생성 및 이동
mkdir my_project
cd my_project

# 가상 환경 생성 (이름은 보통 venv 또는 .venv를 사용합니다)
python -m venv myenv
② 가상 환경 활성화 (Activation)
활성화를 하면 터미널 프롬프트 앞에 (myenv)가 표시됩니다.

Windows:

DOS
myenv\Scripts\activate
macOS / Linux:


source myenv/bin/activate
③ 패키지 설치 및 확인
가상 환경이 활성화된 상태에서 라이브러리를 설치하면, 시스템 전체가 아닌 이 가상 환경 안에만 설치됩니다.


# requests 라이브러리 설치 예시
pip install requests

# 설치된 패키지 목록 확인
pip list
④ 가상 환경 내에서 코드 실행 (example.py)
가상 환경 내의 파이썬 인터프리터가 해당 라이브러리를 인식하는지 확인하는 코드입니다.

Python
import sys
import requests

# 현재 실행 중인 파이썬 경로 확인 (가상 환경 경로가 출력됨)
print("Python Path:", sys.executable)

# 설치한 라이브러리 작동 확인
response = requests.get("https://www.google.com")
print("Google Status Code:", response.status_code)
⑤ 가상 환경 종료 (Deactivation)
작업이 끝나면 다음 명령어로 가상 환경을 빠져나옵니다.


deactivate
```
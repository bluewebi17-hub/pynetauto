### Python 설치

- 윈도우(Windows): C:\Python312 경로 설치

        윈도우에서는 설치 시 '사용자 정의 설치'를 통해 경로를 직접 지정하는 것이 핵심입니다.

        설치 단계

            다운로드: python.org에서 Windows installer (64-bit)를 내려받습니다.
            설치 시작: 실행 파일(.exe)을 관리자 권한으로 실행합니다.

        초기 설정:

            [Add python.exe to PATH]를 반드시 체크합니다.
            [Customize installation]을 선택합니다.

        Optional Features: 모든 항목이 체크된 상태로 [Next]를 누릅니다.

        Advanced Options (중요):

            [Install for all users]를 체크합니다 (C드라이브 루트 설치 시 권한 문제 방지).
            [Customize install location] 칸에 기존 경로를 지우고 C:\Python312를 직접 입력합니다.

        설치 완료: [Install] 버튼을 눌러 마무리합니다.

- 우분투(Ubuntu Linux): PPA 방식 설치

        우분투는 시스템 라이브러리와 파이썬이 밀접하게 연결되어 있으므로, deadsnakes PPA를 사용하여 기존 시스템을 건드리지 않고 3.12 버전을 추가로 설치하는 것이 가장 안전합니다.

        설치 명령어
        터미널을 열고 아래 명령어를 순서대로 입력하세요.
            
            # 1. 패키지 업데이트 및 저장소 도구 설치
            sudo apt update
            sudo apt install software-properties-common -y

            # 2. deadsnakes PPA 저장소 추가
            sudo add-apt-repository ppa:deadsnakes/ppa -y
            sudo apt update

            # 3. Python 3.12 설치
            sudo apt install python3.12 python3.12-venv python3.12-dev -y


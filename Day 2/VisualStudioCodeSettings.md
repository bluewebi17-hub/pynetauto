### Visual Studio Code Remote SSH & SSH Key 생성, 적용

1. 로컬 PC에서 SSH 키 쌍(Key Pair) 생성

        먼저 접속을 시도할 로컬 PC(Windows, macOS, Linux 등)에서 암호 대신 사용할 공개키와 개인키를 생성해야 합니다.

        터미널(또는 PowerShell) 실행

        키 생성 명령어 입력:

            ssh-keygen -t rsa -b 4096
            저장 위치 확인: 엔터를 치면 기본 경로(~/.ssh/id_rsa)에 저장됩니다.

            Passphrase 설정: 암호를 아예 안 물어보게 하려면 아무것도 입력하지 않고 엔터를 두 번 누릅니다.

            결과적으로 id_rsa(개인키)와 id_rsa.pub(공개키) 파일이 생성됩니다.

2. Ubuntu 서버에 공개키 등록

        서버가 로컬 PC를 신뢰할 수 있도록, 방금 만든 공개키(id_rsa.pub) 내용을 서버에 복사해야 합니다.

        방법 A: ssh-copy-id 사용 (가장 간편)
            로컬 터미널에서 아래 명령어를 입력합니다.
            ssh-copy-id 유저이름@서버IP주소
            서버의 비밀번호를 한 번 입력하면 자동으로 키가 등록됩니다.

        방법 B: 수동 등록 (명령어가 안 될 경우)
            로컬의 id_rsa.pub 파일 내용을 복사합니다.
            서버에 접속하여 아래 과정을 수행합니다.
        
        mkdir -p ~/.ssh
        chmod 700 ~/.ssh
        echo "복사한_공개키_내용" >> ~/.ssh/authorized_keys
        chmod 600 ~/.ssh/authorized_keys

3. VS Code Remote - SSH 확장 설치

        VS Code 실행 후 왼쪽 사이드바의 Extensions(확장) 아이콘(Ctrl+Shift+X)을 클릭합니다.
        "Remote - SSH"를 검색하여 Microsoft에서 제작한 확장을 설치합니다.

4. SSH 접속 설정(Config) 구성

        이제 VS Code가 어디로 접속해야 할지 알려주어야 합니다.
        VS Code 왼쪽 하단의 [><] (Open a Remote Window) 아이콘을 클릭합니다.
        Open SSH Config File...을 선택하고, 사용자의 .ssh/config 파일을 엽니다.

        아래 양식에 맞춰 내용을 입력하고 저장합니다.
        
        Host my-ubuntu-server           # 본인이 식별하기 위한 이름
            HostName 192.168.x.x        # 서버의 실제 IP 주소 또는 도메인
            User ubuntu                 # 서버 접속 계정명
            IdentityFile ~/.ssh/id_rsa  # 로컬에 있는 개인키 경로 (필요시)

5. 서버 접속 및 확인

        다시 왼쪽 하단의 [><] 아이콘 클릭 후 Connect to Host...를 선택합니다.
        위에서 설정한 my-ubuntu-server를 클릭합니다.
        새 창이 열리며 서버의 운영체제(Linux)를 선택하라는 메시지가 나오면 Linux를 선택합니다.
        SSH Key가 정상적으로 등록되었다면, 비밀번호 입력 창 없이 바로 하단 상태 표시줄에 SSH: my-ubuntu-server가 표시되며 연결됩니다.
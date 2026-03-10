### 리눅스 종류

        - CentOS -> 록키 리눅스(Rocky Linux) 또는 알마 리눅스(AlmaLinux)
          Rocky Linkx: https://rockylinux.org/
          AlmaLinux: https://almalinux.org/

        - Ubuntu
          https://ubuntu.com/

### 디렉토리 확인 및 이동

        pwd (present working directory): 현재 내가 위치한 디렉토리의 전체 경로를 출력합니다.

        ls (list segment): 현재 디렉토리에 있는 파일과 디렉토리 목록을 보여줍니다.

        ls [디렉토리명]: 해당 디렉토리 안에 무엇이 있는지 확인합니다.

        ls -a: 숨겨진 파일(파일명이 .으로 시작하는 파일)까지 모두 표시합니다.

        cd (change directory): 디렉토리를 이동합니다.

        cd: 사용자의 홈 디렉토리로 즉시 이동합니다.

        cd ..: 현재 위치보다 한 단계 상위 디렉토리로 이동합니다.

        cd ~: 홈 디렉토리(루트)로 가는 단축키입니다.

        dir (directory): ls와 유사하게 파일 및 디렉토리 목록을 보여줍니다.

### 파일 및 디렉토리 생성/삭제/관리

        mkdir (make directory): 새로운 디렉토리를 생성합니다.

        touch [파일명]: 내용이 없는 빈 파일을 생성하거나, 이미 존재하는 파일의 타임스탬프를 현재 시간으로 갱신합니다.

        rm 또는 rm -r (remove): 파일이나 디렉토리를 삭제합니다. (-r 옵션은 디렉토리 삭제 시 내부 내용까지 모두 삭제할 때 사용합니다.)

        rmdir (remove directory): 비어 있는 디렉토리를 삭제합니다.

        cp (copy): 파일을 복사합니다.

        cp -a [디렉토리A] [디렉토리B]: 디렉토리 전체를 복사할 때 사용하며, 권한 등 속성 정보까지 그대로 복사합니다.

        mv (move): 파일이나 디렉토리를 이동시키거나 이름을 변경할 때 사용합니다.

### 검색 및 탐색

        find: 시스템 내에서 특정 조건에 맞는 파일을 찾습니다.

        예: find ./ -name myfile01.txt (현재 폴더에서 해당 이름의 파일 검색)

        grep: 파일 내부의 텍스트 내용 중 특정 문자열을 검색합니다.

        예: grep -r "myfile" ./* (현재 폴더의 모든 파일에서 "myfile"이라는 단어 검색)
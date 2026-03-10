### 현재 상태 Docker Image 생성

```
GNS3-VM Shell에서 Commit 실행

$ docker ps(컨테이너ID 확인)
$ docker commit 컨테이너ID UbuntuServer:v1
$ docker images
$ exit


GNS3 메뉴에서
Edit -> Preferences -> Docker containers -> New
방금 만든 my-dev-server:v1을 선택해서 등록
```
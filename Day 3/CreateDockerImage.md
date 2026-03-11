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

### Docker Image 재부팅시 특정 경로의 내용 저장

``
GNS3 관메뉴에서 
Edit -> Preferences -> Docker containers -> 해당 이미지 선택 
-> Edit -> Advanced -> Additional directories to make persistent that 
are not included in the image VOLUMES config. On directory per line.
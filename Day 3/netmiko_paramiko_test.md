### C3725
```
configure terminal
hostname R1
ip domain-name lab.local
crypto key generate rsa modulus 2048
ip ssh version 2
ip ssh time-out 60
ip ssh authentication-retries 3
username admin privilege 15 password cisco
interface FastEthernet 0/0
 ip address 192.168.229.20 255.255.255.0
 duplex full
 speed 100
 no shutdown
 exit
interface FastEthernet 0/1
 ip address 7.7.7.2 255.255.255.0
 no shutdown
 exit
line vty 0 4
 login local
 transport input ssh
 logging synchronous
 exit
end
write memory
```
```
# configure terminal                     # 전역 설정 모드(Global Configuration Mode)로 진입
# hostname R1                            # 라우터의 이름을 'R1'으로 설정
# ip domain-name lab.local               # 암호화 키 생성을 위한 도메인 이름 설정

# # SSH 보안 설정을 위한 RSA 키 생성 (2048비트 크기)
# crypto key generate rsa modulus 2048   

# ip ssh version 2                       # 보다 보안이 강화된 SSH 버전 2 사용
# ip ssh time-out 60                     # SSH 접속 시도 후 60초간 응답 없으면 연결 끊기
# ip ssh authentication-retries 3        # 인증 실패 허용 횟수를 3회로 제한

# # 관리자 계정 생성 (사용자명: admin, 권한 레벨: 15(최고), 비밀번호: cisco)
# username admin privilege 15 password cisco

# # 내부망 또는 관리용 인터페이스 설정 (FastEthernet 0/0)
# interface FastEthernet 0/0
#  ip address 192.168.229.20 255.255.255.0 # IP 주소와 서브넷 마스크 할당
#  duplex full                            # 전이중 통신(양방향 동시 통신) 설정
#  speed 100                              # 통신 속도를 100Mbps로 고정
#  no shutdown                            # 인터페이스 활성화 (기본은 비활성 상태)
#  exit

# # 외부망 또는 타 장비 연결용 인터페이스 설정 (FastEthernet 0/1)
# interface FastEthernet 0/1
#  ip address 7.7.7.2 255.255.255.0       # IP 주소 할당
#  no shutdown                            # 인터페이스 활성화
#  exit

# # 가상 터미널(VTY) 설정 (원격 접속 라인 0번부터 4번까지 총 5개)
# line vty 0 4
#  login local                            # 라우터에 생성된 로컬 계정으로 로그인 인증
#  transport input ssh                    # 텔넷(Telnet)을 차단하고 SSH 접속만 허용
#  logging synchronous                    # 명령어 입력 중 시스템 로그 메시지가 방해하지 않도록 정렬
#  exit

# end                                    # 설정 모드 종료 및 특권 실행 모드로 복귀
# write memory                           # 현재 설정을 NVRAM에 저장 (재부팅 시 유지)
```
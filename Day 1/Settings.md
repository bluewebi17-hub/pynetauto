### VMware GNS3 VM 실행시 가상화 오류 발생시

        - 코어 격리 -> 끔
        - 재부팅
        - 검색 - > 로컬 그룹 정책 편집기(gpedit.msc) -> 관리 템플릿 -> 시스템 -> Device Guard -> 가상화 기반 보안 켜기(사용안함)
        - bcdedit /set hypervisorlaunchtype off
        - 재부팅

### Winpcap 4.1.8 설치후 Loopback이 안되는 경우 
      
        # NetGroup Packet Filter Driver service 확인, 정지, 실행
        sc query npf
        net stop npf
        net start npf

        # 재부팅하면 잘 실행됨. Npcap를 설치하면 Loopback이 안됨. KM-TEST를 사용하는 경우 
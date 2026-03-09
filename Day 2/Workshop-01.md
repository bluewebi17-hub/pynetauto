### WorkShop-01 설정

<img src="https://gitlab.ideacube.co.kr/ideacube/pynetauto/-/raw/main/Day%202/WorkShop-01.png?ref_type=heads">


- R1 설정

        enable
        configure terminal

        interface FastEthernet0/0
        ip address 192.168.229.20 255.255.255.0
        no shutdown
        exit

        interface FastEthernet0/1
        ip address 7.7.7.2 255.255.255.0
        no shutdown
        exit

        ip route 0.0.0.0 0.0.0.0 192.168.229.2

        access-list 1 permit 7.7.7.0 0.0.0.255
        ip nat inside source list 1 interface FastEthernet0/0 overload

        interface FastEthernet0/0
        ip nat outside
        exit

        interface FastEthernet0/1
        ip nat inside
        exit

        end
        write


- PC-1 설정

        show ip(ip 확인)
        ip dhcp(ip를 dhcp로 부터 ip를 받음)
        disconnect(terminal 끊음)


- UbuntuServer 설정

        # apt update 
        # apt install openssh-server sudo software-properties-common
        # add-apt-repository ppa:deadsnakes/ppa
        # apt update
        # apt install python3.12 python3.12-venv python3.12-dev
        # python3.12 --version

        # useradd -m -s /bin/bash user1
        # passwd user1
        # usermod -aG sudo user1
        # sudo visudo

                # 파일의 맨 아래 부분에 다음 한 줄을 추가 
                user1 ALL=(ALL) NOPASSWD: ALL

        # service ssh status
        # service ssh start
        # systemctl enable ssh

        - edit config를 선택해서 다음의 내용 수정
        auto eth0
        iface eth0 inet static
                address 192.168.229.10
                netmask 255.255.255.0
                gateway 192.168.229.2
                up echo nameserver 8.8.8.8 > /etc/resolv.conf
                # 아래 두 줄처럼 'up'을 앞에 붙여주면 네트워크가 켜질 때 실행됨.
                up mkdir -p /var/run/sshd
                up /usr/sbin/sshd


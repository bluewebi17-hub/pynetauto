### WorkShop-02 설정


<img src="https://gitlab.ideacube.co.kr/ideacube/pynetauto/-/raw/main/Day%204/WorkShop-02.png">


- R1(Cisco 3725): 192.168.229.134
```
configure terminal
interface FastEthernet 0/0
 no ip address dhcp
 ip address 192.168.229.134 255.255.255.0
 speed 100
 duplex full
 no shutdown
exit
interface FastEthernet 0/1
 ip address 7.7.7.2 255.255.255.0
 no shutdown
exit
ip domain-lookup
ip name-server 192.168.229.2
ip route 0.0.0.0 0.0.0.0 192.168.229.2
router ospf 1
end
write memory
```

- Loopback: 7.7.7.1

- Host-PC(Cloud): 7.7.7.2
 
- NAT-1(NAT)

- Ethernetswitch-1(Switch1)

- PC-1(VPCS): 192.168.229.132

- CentOS 7.5(VM): 192.168.229.133

- SW1: 192.168.229.101
```
configure terminal
service password-encryption
enable secret cisco123
username autoadmin secret cisco123
interface vlan 1
ip address 192.168.229.101 255.255.255.0
no shutdown
exit
line vty 0 15
login local
transport input all
logging synchronous
no exec-timeout
line con 0
logging synchronous
no exec-timeout
end
write memory

configure terminal
spanning-tree vlan 1 root primary
exit
write memory
```

- R2: 192.168.229.10
```
configure terminal
service password-encryption
interface GigabitEthernet 0/0
ip add 192.168.229.10 255.255.255.0
no shutdown
exit
ip domain-lookup
ip name-server 192.168.229.2
ip route 0.0.0.0 0.0.0.0 192.168.229.2
enable secret cisco123
username autoadmin secret cisco123
line vty 0 15
login local
transport input all
end
write memory
```
- SW2: 192.168.229.102
```
configure terminal
hostname SW2
no ip domain-lookup
enable secret cisco123
username autoadmin privilege 15 secret cisco123
interface vlan 1
ip address 192.168.229.102 255.255.255.0
no shutdown
exit
line vty 0 15
login local
transport input all
logging synchronous
no exec-timeout
line con 0
logging synchronous
no exec-timeout
end
write memory
```

- SW3: 192.168.229.103
```
configure terminal
hostname SW3
no ip domain-lookup
enable secret cisco123
username autoadmin privilege 15 secret cisco123
interface vlan 1
ip address 192.168.229.103 255.255.255.0
no shutdown
exit
line vty 0 15
login local
transport input all
logging synchronous
no exec-timeout
line con 0
logging synchronous
no exec-timeout
end
write memory
```
- SW2: 192.168.229.102

- SW3: 192.168.229.103





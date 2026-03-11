import paramiko
from netmiko import ConnectHandler

try:
    # Netmiko connection (권장)
    device = {
        'device_type': 'cisco_ios',
        'ip': '192.168.229.20',  # C3725 라우터 주소
        'username': 'admin',
        'password': 'cisco',
        'secret': 'cisco',  # Enable 패스워드
        'timeout': 10,
    }
    
    net_connect = ConnectHandler(**device)
    
    # Enable 모드로 진입
    net_connect.enable()
    
    # 디바이스 정보 조회
    print("=== show version ===")
    output = net_connect.send_command('show version')
    print(output)
    
    print("\n=== show running-config ===")
    output = net_connect.send_command('show running-config | include version')
    print(output)
    
    net_connect.disconnect()
    
except Exception as e:
    if 'timeout' in str(e).lower():
        print("[오류] 연결 타임아웃 - 라우터 IP와 네트워크를 확인하세요")
    else:
        print(f"[오류] {type(e).__name__}: {e}")
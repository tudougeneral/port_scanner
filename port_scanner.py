"""
端口扫描器 - 渗透测试信息收集工具
支持多线程、Banner抓取、服务识别
"""
import socket
import sys
import threading
from datetime import datetime
SERVICES={
    21:'FTP',
    22:'SSH',
    23:'Telnet',
    25:'SMIP',
    80:'HTTP',
    443:'HTTPS',
    445:'SMB',
    3306:'MySQL',
    3389:'RDP',
    8080:'HTTP Proxy',
    27017:'MongoDB',
}
def get_banner(ip,get,timeout=3):
    try:
        s=socket.socket()
        s.settimeout(timeout)
        s.connect((ip,port))
        s.send(b'HEAD / HTTP/1.0\r\n\r\n')
        banner=s.recv(1024).decode().strip()
        return banner[:100]
    except:
        return None
    finally:
        s.close()
def scan_port(ip,port,timeout=1):
    try:
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(timeout)
        result=s.connect_ex((ip,port))
        if result == 0:
            service=SERVICES.get(port,'Unknow')
            banner=get_banner(ip,port)
            if banner:
                print(f'[+]{port:5d}/tcp - {service:12s} - {banner[:50]}')
            else:
                print(f'[+]{port:5d}/tcp - {service} ')
        s.close()
    except:
        pass
def main():
    """
    程序入口函数
    """
    if len(sys.argv)!=2:
        print(f'Usage: python{sys.argv[0]} <target>')
        print(f'Example: python{sys.argv[0]} 192.168.1.1')
        sys.exit(1)
    target=sys.argv[1]
    print(f'\n[*]Scanning {target}')
    print(f'[*]Start time: {datetime.now()}\n')
    threads=[]
    for port in range(1,1025):
        t=threading.Thread(target=scan_port,args=(target,port))
        threads.append(t)
        t.start()
    print(f'\n[*]Scan completed at {datetime.now()}')
if __name__ == '__main__':
    main()
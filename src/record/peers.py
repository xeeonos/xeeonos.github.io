import socket,json,time,subprocess,hashlib
P=[("172.17.0.201","Emma’s Phone","mobile","Pixel"),("172.17.0.202","Living Room TV","web","Browser"),("172.17.0.203","Studio Laptop","desktop","Linux")]
for ip,*_ in P: subprocess.run(["ip","addr","add",ip+"/16","dev","eth0"],stderr=subprocess.DEVNULL)
S=[]
for ip,*_ in P:
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.setsockopt(socket.IPPROTO_IP,socket.IP_MULTICAST_IF,socket.inet_aton(ip)); s.setsockopt(socket.IPPROTO_IP,socket.IP_MULTICAST_LOOP,1); s.bind((ip,0)); S.append(s)
while True:
    for s,(ip,a,k,m) in zip(S,P):
        s.sendto(json.dumps(dict(alias=a,version="2.0",deviceModel=m,deviceType=k,fingerprint=hashlib.sha256(a.encode()).hexdigest().upper(),port=53317,protocol="https",download=False,announce=False)).encode(),("224.0.0.167",53317))
    time.sleep(1)

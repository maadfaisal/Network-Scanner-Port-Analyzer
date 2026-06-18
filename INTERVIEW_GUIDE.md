# Microsoft Technical Support Engineer Interview Guide

This guide contains 100 carefully curated interview questions and detailed answers designed for a candidate applying for a Technical Support Engineer (TSE) or Network Engineer role at Microsoft. It leverages the concepts implemented in the **Network Scanner & Port Analyzer** project.

## Section 1: Python & Multithreading (Q1 - Q15)

**1. Why use Python for network scripting instead of Bash or PowerShell?**
Python provides platform independence, a rich standard library (`socket`), and excellent third-party ecosystem, making complex data structures and multithreading easier to implement than shell scripts.

**2. What is the Global Interpreter Lock (GIL) in Python?**
The GIL is a mutex that protects access to Python objects, preventing multiple native threads from executing Python bytecodes at once.

**3. If the GIL exists, why does multithreading improve the port scanner's performance?**
Port scanning is I/O-bound (waiting for network responses). The GIL is released during I/O operations, allowing other threads to run concurrently.

**4. What is `ThreadPoolExecutor` and why use it over manual `threading.Thread`?**
It provides a high-level interface for asynchronously executing callables, managing a pool of worker threads automatically rather than manually creating, starting, and joining threads.

**5. How do you handle exceptions inside a ThreadPoolExecutor?**
Exceptions raised inside the thread are caught by the executor and re-raised when `future.result()` is called. We wrap `future.result()` in a try-except block.

**6. Explain the difference between lists and dictionaries in Python. How does it apply to this tool?**
Lists are ordered, mutable collections of items. Dictionaries are key-value pairs. This tool uses dictionaries to map ports to services (O(1) lookup) and lists to store the final sequential scan results.

**7. How do you parse command-line arguments in Python?**
Using the `argparse` or `sys.argv` modules. (Though this tool uses an interactive CLI, `argparse` is standard for headless execution).

**8. What is the purpose of `__init__.py`?**
It treats a directory as a Python package, allowing its modules to be imported.

**9. How do you write data to a CSV file in Python?**
Using the `csv` module, specifically `csv.DictWriter` to write a list of dictionaries directly to a file with headers.

**10. What does the `with` statement do?**
It simplifies exception handling by encapsulating common preparation and cleanup tasks (context management). For sockets and files, it ensures they are automatically closed.

**11. Explain `*args` and `**kwargs`.**
`*args` passes a variable number of non-keyword arguments, `**kwargs` passes a variable number of keyword arguments to a function.

**12. How does garbage collection work in Python?**
Python uses reference counting and a cyclic garbage collector to reclaim memory.

**13. What is a decorator?**
A function that modifies the behavior of another function or class.

**14. What is a lambda function?**
An anonymous, inline function defined with the `lambda` keyword, often used for short operations like sorting keys.

**15. How do you format strings in Python 3?**
Using f-strings (`f"Hello {name}"`), the `.format()` method, or the older `%` formatting.

## Section 2: Sockets & Port Scanning (Q16 - Q30)

**16. What is a network socket?**
An endpoint of a two-way communication link between two programs running on the network.

**17. What is the difference between `SOCK_STREAM` and `SOCK_DGRAM`?**
`SOCK_STREAM` is for TCP (connection-oriented, reliable), `SOCK_DGRAM` is for UDP (connectionless, unreliable).

**18. Why does the port scanner use `connect_ex` instead of `connect`?**
`connect` throws an exception on failure, which is expensive to catch repeatedly. `connect_ex` returns a C-style error indicator (e.g., 0 for success).

**19. What does it mean if a port is "filtered"?**
Packets sent to the port are dropped without a response (no RST packet), usually indicating a firewall is blocking the traffic. Our tool detects this via socket timeout.

**20. What is "banner grabbing"?**
Sending a request to an open port and reading the response payload (the banner) to identify the software and version running on that port.

**21. Why might a port be open but return no banner?**
The service might require a specific protocol handshake (like TLS), might be configured not to reveal a banner for security, or the socket timed out before the server replied.

**22. How do you set a socket timeout in Python?**
Using `socket.settimeout(seconds)`.

**23. What port is HTTP, and what port is HTTPS?**
HTTP is 80, HTTPS is 443.

**24. What port does RDP use?**
3389.

**25. What port does SMB use?**
445 (and historically 139).

**26. How do you close a socket?**
Calling `socket.close()`, or automatically by using a `with` statement.

**27. Can you scan UDP ports using `connect_ex`?**
Technically yes, but it's unreliable. UDP doesn't have a handshake. A "success" just means the local OS sent the packet, not that the remote host received it or is listening.

**28. What is an ephemeral port?**
A temporary port assigned by the OS for the client side of a connection (usually in the range 49152-65535).

**29. What is a SYN scan vs a TCP Connect scan?**
A SYN scan only sends the first packet of the handshake (stealthier, requires root/admin). A TCP Connect scan (which our tool uses) completes the full handshake.

**30. Why is a full TCP scan "noisy"?**
It completes the handshake, which is almost always logged by the target server's application logs (e.g., IIS or Apache).

## Section 3: TCP/IP & Networking Fundamentals (Q31 - Q55)

**31. What is the OSI model? Name the 7 layers.**
A conceptual framework for network communication. 1: Physical, 2: Data Link, 3: Network, 4: Transport, 5: Session, 6: Presentation, 7: Application.

**32. At which OSI layer does an IP address operate?**
Layer 3 (Network).

**33. At which OSI layer does a MAC address operate?**
Layer 2 (Data Link).

**34. At which OSI layer does a Port number operate?**
Layer 4 (Transport).

**35. Explain the TCP 3-way handshake.**
SYN -> SYN-ACK -> ACK.

**36. How does TCP teardown a connection?**
Using FIN packets (FIN -> ACK -> FIN -> ACK) or abruptly with an RST packet.

**37. What is a subnet mask?**
A 32-bit number that masks an IP address, dividing it into network address and host address.

**38. What is CIDR notation?**
Classless Inter-Domain Routing. e.g., `/24` means the first 24 bits are the network mask (equivalent to `255.255.255.0`).

**39. What is the difference between a public and private IP?**
Private IPs are non-routable on the internet (e.g., `192.168.x.x`, `10.x.x.x`). Public IPs are globally unique and routable.

**40. What is NAT?**
Network Address Translation. It translates private IPs on a local network to a single public IP to access the internet.

**41. What is ARP?**
Address Resolution Protocol. Maps an IP address to a MAC address on a local network.

**42. How does ping work?**
It uses ICMP Echo Request and Echo Reply messages to test reachability.

**43. Why might ping fail but a web server still loads?**
The server or a firewall is blocking ICMP traffic but allowing TCP traffic on port 80/443.

**44. What is traceroute/tracert?**
A tool that traces the path a packet takes to a destination by incrementally increasing the Time To Live (TTL) field.

**45. What is MTU?**
Maximum Transmission Unit. The largest size packet or frame that can be sent in a single network transaction.

**46. What happens if a packet exceeds the MTU?**
It is fragmented, or if the "Don't Fragment" bit is set, it is dropped and an ICMP "Fragmentation Needed" message is returned.

**47. What is DHCP?**
Dynamic Host Configuration Protocol. Automatically assigns IP addresses to devices on a network.

**48. What is an APIPA address?**
Automatic Private IP Addressing (`169.254.x.x`). Assigned by Windows when a DHCP server cannot be reached.

**49. What is IPv6 and why do we need it?**
The successor to IPv4, using 128-bit addresses to solve the IPv4 address exhaustion problem.

**50. What is the loopback address?**
`127.0.0.1` (IPv4) or `::1` (IPv6). It routes traffic back to the local machine.

**51. What is the difference between a switch and a router?**
A switch operates at Layer 2 (MAC addresses) to connect devices on the same LAN. A router operates at Layer 3 (IP addresses) to connect different networks.

**52. What is a VLAN?**
Virtual Local Area Network. A logical grouping of devices on one or more LANs.

**53. What is a Default Gateway?**
The router that traffic is sent to when the destination IP is not on the local subnet.

**54. What is a proxy server?**
An intermediary server that forwards requests from clients to other servers.

**55. What is a Reverse Proxy?**
An intermediary server that sits in front of backend servers and forwards client requests to those servers (e.g., NGINX or Application Gateway).

## Section 4: DNS (Q56 - Q65)

**56. What does DNS stand for and what does it do?**
Domain Name System. Translates domain names to IP addresses.

**57. What is an A record?**
Maps a hostname to an IPv4 address.

**58. What is an AAAA record?**
Maps a hostname to an IPv6 address.

**59. What is a CNAME?**
Canonical Name. Maps an alias hostname to the true (canonical) hostname.

**60. What is an MX record?**
Mail Exchange. Specifies the mail server responsible for accepting email messages on behalf of a domain.

**61. What is a TXT record?**
Text record. Holds arbitrary text data, often used for email validation (SPF, DKIM, DMARC) and domain ownership verification.

**62. What is an NS record?**
Name Server record. Delegates a DNS zone to use the given authoritative name servers.

**63. What port does DNS use?**
Port 53. It primarily uses UDP for standard queries, and TCP for zone transfers or when responses exceed 512 bytes.

**64. What happens when you flush the DNS cache?**
It clears locally stored DNS lookups, forcing the OS to query the configured DNS server again.

**65. How do you query DNS from the Windows command line?**
`nslookup` or `Resolve-DnsName` in PowerShell.

## Section 5: Windows Networking & Support Scenarios (Q66 - Q100)

**66. A user reports they cannot browse the internet, but their Skype is working. What is likely the issue?**
DNS failure. Skype uses hardcoded IPs, while browsers rely on DNS to resolve names.

**67. How do you view active network connections in Windows?**
`netstat -ano`

**68. A machine has an IP of 169.254.1.5. What does this indicate?**
The machine failed to reach a DHCP server and assigned itself an APIPA address. Check the physical connection or DHCP server status.

**69. You can ping an IP by address, but `ping hostname` fails. What is the issue?**
DNS resolution failure. Check DNS server configuration.

**70. A web server is running, but external users cannot reach it. Local users can. What is the issue?**
Firewall blocking port 80/443 on the edge router, or missing Port Forwarding/NAT rules.

**71. What does the Windows `route print` command do?**
Displays the local IP routing table.

**72. How do you release and renew an IP in Windows?**
`ipconfig /release` then `ipconfig /renew`.

**73. What is the hosts file in Windows?**
A local file (`C:\Windows\System32\drivers\etc\hosts`) that maps hostnames to IP addresses, overriding DNS.

**74. What is Wireshark?**
A network protocol analyzer used to capture and inspect packets on a network.

**75. What is the difference between TCP Reset (RST) and TCP Fin (FIN)?**
FIN is a graceful termination; RST is an abrupt termination indicating an error or rejected connection.

**76. How do you test if a specific port is open using native Windows tools?**
`Test-NetConnection -ComputerName <IP> -Port <Port>` in PowerShell.

**77. A customer states their web app is slow. How do you determine if it's the network or the application?**
Measure TCP latency (using our tool) to check network speed. If network latency is low, the delay is in the application processing time (Time To First Byte).

**78. What is SMB and what ports does it use?**
Server Message Block, used for file and printer sharing in Windows. It uses Port 445 (TCP).

**79. Why is Port 445 often blocked at the ISP level?**
To prevent the spread of worms (like WannaCry) that exploit SMB vulnerabilities.

**80. What is the purpose of the `ipconfig /flushdns` command?**
To clear the local DNS resolver cache.

**81. How do you check the MAC address of a Windows machine?**
`ipconfig /all` or `getmac`.

**82. What is Promiscuous Mode on a network interface?**
A mode that allows a NIC to pass all traffic it receives to the CPU rather than passing only the frames addressed to it. Used by packet sniffers.

**83. What is an SSL Certificate?**
A digital certificate that authenticates a website's identity and enables an encrypted connection.

**84. If an SSL certificate is expired, what error will a user see?**
A browser warning indicating the connection is not secure or "Your connection is not private" (NET::ERR_CERT_DATE_INVALID).

**85. What is the difference between symmetric and asymmetric encryption?**
Symmetric uses one key to encrypt and decrypt. Asymmetric uses a public key to encrypt and a private key to decrypt (used in TLS handshake).

**86. A user cannot access a shared folder on another PC. Both are on the same network. What do you check?**
Check if Network Discovery and File Sharing are enabled. Ensure the Windows Firewall allows SMB (Port 445). Check permissions on the folder.

**87. How does a load balancer work?**
It distributes incoming network traffic across multiple servers to ensure no single server becomes overwhelmed, improving responsiveness and availability.

**88. What is a 502 Bad Gateway error?**
An HTTP status code indicating that a server acting as a gateway or proxy received an invalid response from an inbound server.

**89. What is a 403 Forbidden error?**
The server understood the request but refuses to authorize it (often due to permissions or IP whitelisting).

**90. What is an IPSec VPN?**
A secure network protocol suite that authenticates and encrypts the packets of data to provide secure encrypted communication between two computers over an IP network.

**91. What is the difference between Active Directory and DNS?**
Active Directory relies heavily on DNS to locate domain controllers. DNS is the naming resolution system, while AD manages objects (users, computers) and authorization.

**92. How would you troubleshoot high packet loss?**
Run `tracert` or `pathping` to identify the hop where the loss begins. Check physical cables, look for duplex mismatches, or network congestion.

**93. What is a Duplex Mismatch?**
When one end of a connection is set to full-duplex and the other to half-duplex, causing collisions and severe performance degradation.

**94. What is QoS?**
Quality of Service. Prioritizing certain types of network traffic (like VoIP) over others to ensure performance during congestion.

**95. A server cannot reach the internet, but can reach the default gateway. What next?**
Check if the router has a route to the internet, check NAT configurations, or verify if an external firewall is blocking outbound traffic.

**96. What is Nmap?**
A popular open-source network mapper and port scanner. (Our Python tool is essentially a lightweight, custom version of Nmap's core functionality).

**97. How do you find the process holding a specific port open in Windows?**
`netstat -ano | findstr <port>`, then use Task Manager or `tasklist` to find the PID.

**98. Why is it important to log application events?**
To have an audit trail for troubleshooting, security incident response, and performance monitoring.

**99. How do you resolve a customer who is irate because their network has been down for hours?**
Acknowledge their frustration, apologize for the impact on their business, assure them you are taking ownership of the issue, and provide a clear plan of action and timeline for updates.

**100. Why do you want to be a Support Engineer at Microsoft?**
*(Candidate should personalize this)* To solve complex technical problems, work with enterprise-level infrastructure, help customers succeed, and continuously learn in a dynamic environment.

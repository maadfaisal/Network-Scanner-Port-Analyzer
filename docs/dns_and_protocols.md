# DNS & Networking Protocols

Understanding the underlying protocols is crucial for network troubleshooting and interpreting the results of the Network Scanner & Port Analyzer.

## The OSI Model
The Open Systems Interconnection (OSI) model conceptualizes network communication into 7 layers:
1. **Physical**: Cables, switches.
2. **Data Link**: MAC addresses, ARP.
3. **Network**: IP routing, ICMP Ping (Subnet Scanner module).
4. **Transport**: TCP/UDP protocols (Port Scanner module).
5. **Session**: Session establishment.
6. **Presentation**: Encryption (SSL/TLS).
7. **Application**: HTTP, DNS, FTP, SSH (Banner Grabbing module).

## Domain Name System (DNS)
DNS translates human-readable domain names (e.g., `google.com`) into IP addresses (e.g., `8.8.8.8`).
- **Forward DNS**: Translating Hostname -> IP. If this fails, the browser cannot find the server, even if the internet is connected.
- **Reverse DNS (PTR)**: Translating IP -> Hostname. Often used by mail servers to verify that the sender's IP legitimately belongs to the claimed domain to prevent spam.

## Common Protocols Scanned

### TCP vs UDP
- **TCP (Transmission Control Protocol)**: Connection-oriented, guarantees delivery. Used by HTTP, SSH, FTP. Our scanner primarily checks TCP ports because it relies on the 3-way handshake.
- **UDP (User Datagram Protocol)**: Connectionless, "fire and forget". Used by DNS, DHCP, Video Streaming. Scanning UDP is slower and less reliable because open UDP ports do not send acknowledgements.

### HTTP vs HTTPS (Ports 80 vs 443)
- **HTTP**: Hypertext Transfer Protocol. Transmits data in plaintext. Highly vulnerable to packet sniffing (Man-in-the-Middle attacks).
- **HTTPS**: HTTP Secure. Encrypts the data payload using TLS/SSL. Port 443.

### File Transfer (Ports 21 vs 22)
- **FTP (Port 21)**: File Transfer Protocol. Plaintext, insecure.
- **SSH/SFTP (Port 22)**: Secure Shell / SSH File Transfer Protocol. Encrypted, standard for secure remote server administration.

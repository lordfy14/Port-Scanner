Python Port Scanner



A lightweight TCP port scanner built with Python for educational purposes and authorized security testing.



The project demonstrates TCP socket programming, concurrent scanning, service identification, basic banner grabbing, JSON reporting, and automated testing with Pytest.



Legal Notice: Only scan systems that you own or have explicit permission to test.



Features

TCP connect scanning

Concurrent port scanning using ThreadPoolExecutor

Scan individual ports

Scan port ranges

Scan multiple specific ports

Basic service identification

Optional banner grabbing

JSON report export

Configurable connection timeout

Automated tests with Pytest

Colored terminal output

Graceful interruption with Ctrl+C

Technologies

Python

TCP/IP

socket

concurrent.futures

argparse

JSON

Pytest

Colorama

Project Structure



Port Scanner/



├── port\_scanner.py

├── tests/

│ └── test\_port\_scanner.py

└── README.md



Installation



Clone the repository:



git clone https://github.com/lordfy14/port-scanner.git



Enter the project directory:



cd port-scanner



Install the dependencies:



python -m pip install colorama pytest



Usage

Basic scan



Scan the default range of ports (1-1024):



python port\_scanner.py 127.0.0.1



Scan a specific port



python port\_scanner.py 127.0.0.1 -p 8080



Scan a range



python port\_scanner.py 127.0.0.1 -p 1-1024



Scan multiple ports



python port\_scanner.py 127.0.0.1 -p 22,80,443,8080



Change the timeout



python port\_scanner.py 127.0.0.1 -p 1-1024 -t 1



Change the number of workers



python port\_scanner.py 127.0.0.1 -p 1-1024 -w 50



Enable banner grabbing



python port\_scanner.py 127.0.0.1 -p 22,80,8080 -b



Export results to JSON



python port\_scanner.py 127.0.0.1 -p 1-1024 -o scan.json



Example



Example scan against a local HTTP server:



=============================================

PYTHON PORT SCANNER



Alvo : 127.0.0.1

IP : 127.0.0.1

Portas : 1

Workers : 100

Timeout : 0.5s



Iniciando scan...



┌──────────┬────────────┬──────────────────┐

│ PORT │ STATE │ SERVICE │

├──────────┼────────────┼──────────────────┤

│ 8080 │ OPEN │ unknown │

└──────────┴────────────┴──────────────────┘



\[+] Open ports: 1



Scan concluído em 0.02 segundos.



Testing



The project includes automated tests using Pytest.



Run the test suite:



python -m pytest -v



Current tests cover:



Single port parsing

Multiple port parsing

Port ranges

Mixed port specifications

Duplicate ports

Invalid port numbers

Empty port input

Detection of an open local port

Detection of a closed local port



Current test result:



10 passed



How It Works



The scanner uses TCP sockets to attempt connections to the selected ports.



Open



A successful TCP connection indicates that a service is accepting connections on the port.



Closed



The connection attempt is rejected, indicating that no service is accepting connections on that port.



Filtered



A timeout or socket error may indicate that traffic is being filtered or that the host is unreachable.



The scanner uses Python's ThreadPoolExecutor to perform multiple connection attempts concurrently.



Example Test Environment



For local testing, a temporary HTTP server can be started with:



python -m http.server 8080



Then scan it:



python port\_scanner.py 127.0.0.1 -p 8080



Expected result:



8080 OPEN unknown



This allows the scanner to be tested without interacting with external systems.



Limitations



This project is intentionally lightweight and educational.



It is not intended to replace professional network security tools such as Nmap.



Current limitations include:



TCP connect scanning only

IPv4 only

No UDP scanning

No SYN/half-open scanning

Basic service identification

Basic banner grabbing

No operating-system fingerprinting

No advanced service/version detection

No stealth or evasion features

Learning Objectives



This project was created to practice practical cybersecurity and Python development concepts:



TCP/IP networking

Python sockets

Concurrent programming

Network service discovery

Exception handling

Command-line interfaces

JSON data handling

Automated testing

Security tooling development

Future Improvements



Planned improvements may include:



&#x20;Better service/version detection

&#x20;IPv6 support

&#x20;CSV report generation

&#x20;Progress indicator

&#x20;Improved banner detection

&#x20;Additional automated tests

&#x20;Code coverage reporting

&#x20;GitHub Actions CI

&#x20;Configuration file support

Author



Carlos



Cybersecurity enthusiast focused on:



Web Application Security

Penetration Testing

Python

Linux

Networking

Security Research

License



This project is licensed under the MIT License.



Responsible Use



This tool is intended for:



Personal laboratories

CTF environments

Educational purposes

Systems you own

Authorized security assessments



Do not scan systems without authorization.


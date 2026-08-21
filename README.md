\# Python Port Scanner



A lightweight TCP port scanner developed in Python for educational purposes and authorized security testing.



The project focuses on network programming, TCP socket communication, concurrent scanning, service identification, command-line interfaces, JSON reporting, and automated testing.



> \*\*Disclaimer:\*\* Only use this tool against systems you own or have explicit authorization to test.



\---



\## Features



\- TCP connect scanning

\- Concurrent port scanning with `ThreadPoolExecutor`

\- Single-port scanning

\- Port-range scanning

\- Multiple port selection

\- Basic service identification

\- Optional banner grabbing

\- JSON result export

\- Configurable timeout

\- Configurable worker count

\- Colored terminal output

\- Graceful interruption with `Ctrl+C`

\- Automated tests with Pytest



\---



\## Technologies



| Technology | Purpose |

|---|---|

| Python | Core implementation |

| `socket` | TCP connections |

| `concurrent.futures` | Concurrent scanning |

| `argparse` | Command-line interface |

| JSON | Scan result export |

| Colorama | Terminal formatting |

| Pytest | Automated testing |



\---



\## Project Structure



```text

port-scanner/

│

├── port\_scanner.py

│

├── tests/

│   └── test\_port\_scanner.py

│

└── README.md

```



\---



\## Installation



Clone the repository:



```bash

git clone https://github.com/lordfy14/port-scanner.git

```



Enter the project directory:



```bash

cd port-scanner

```



Install the required dependencies:



```bash

python -m pip install colorama pytest

```



\---



\## Usage



\### Scan the default port range



```bash

python port\_scanner.py 127.0.0.1

```



By default, the scanner checks ports `1-1024`.



\### Scan a specific port



```bash

python port\_scanner.py 127.0.0.1 -p 8080

```



\### Scan a port range



```bash

python port\_scanner.py 127.0.0.1 -p 1-1024

```



\### Scan multiple ports



```bash

python port\_scanner.py 127.0.0.1 -p 22,80,443,8080

```



\### Change the timeout



```bash

python port\_scanner.py 127.0.0.1 -p 1-1024 -t 1

```



\### Change the number of workers



```bash

python port\_scanner.py 127.0.0.1 -p 1-1024 -w 50

```



\### Enable banner grabbing



```bash

python port\_scanner.py 127.0.0.1 -p 22,80,8080 -b

```



\### Export scan results to JSON



```bash

python port\_scanner.py 127.0.0.1 -p 1-1024 -o scan.json

```



\---



\## Example



For a safe local test, start a temporary HTTP server:



```bash

python -m http.server 8080

```



Then scan the local service:



```bash

python port\_scanner.py 127.0.0.1 -p 8080

```



Example output:



```text

=============================================

&#x20;            PYTHON PORT SCANNER

=============================================



Alvo       : 127.0.0.1

IP         : 127.0.0.1

Portas     : 1

Workers    : 100

Timeout    : 0.5s



Iniciando scan...



┌──────────┬────────────┬──────────────────┐

│ PORT     │ STATE      │ SERVICE          │

├──────────┼────────────┼──────────────────┤

│ 8080     │ OPEN       │ unknown          │

└──────────┴────────────┴──────────────────┘



\[+] Open ports: 1



Scan concluído em 0.02 segundos.

```



\---



\## How It Works



The scanner attempts to establish TCP connections to the selected ports.



\### Open



A successful TCP connection indicates that a service is accepting connections on the port.



\### Closed



The connection attempt is rejected, indicating that no service is accepting connections on that port.



\### Filtered / Unreachable



A timeout or socket error can indicate that traffic is being filtered or that the target is unreachable.



To improve scanning performance, multiple ports can be tested concurrently using Python's `ThreadPoolExecutor`.



\---



\## Testing



The project includes automated tests using Pytest.



Run the complete test suite:



```bash

python -m pytest -v

```



The current test suite covers:



\- Single port parsing

\- Multiple port parsing

\- Port ranges

\- Mixed port specifications

\- Duplicate ports

\- Invalid port numbers

\- Empty port input

\- Detection of an open local port

\- Detection of a closed local port



Current result:



```text

10 passed

```



\---



\## Security Testing Methodology



This project was developed as a practical exercise to understand basic network reconnaissance concepts.



The development process included:



1\. Implementing TCP socket connections

2\. Adding support for configurable port ranges

3\. Implementing concurrent scanning

4\. Adding service identification

5\. Adding optional banner grabbing

6\. Implementing JSON reporting

7\. Creating automated unit tests

8\. Testing against a locally hosted service

9\. Documenting limitations and responsible use



\---



\## Limitations



This is an educational and lightweight scanner.



It is \*\*not intended to replace professional network security tools such as Nmap\*\*.



Current limitations include:



\- TCP connect scanning only

\- IPv4 only

\- No UDP scanning

\- No SYN/half-open scanning

\- Basic service identification

\- Basic banner grabbing

\- No operating-system fingerprinting

\- No advanced version detection

\- No stealth or evasion functionality



\---



\## Future Improvements



Potential improvements include:



\- \[ ] Improved service and version detection

\- \[ ] IPv6 support

\- \[ ] UDP scanning

\- \[ ] CSV report generation

\- \[ ] Progress indicator

\- \[ ] Improved banner detection

\- \[ ] Additional test coverage

\- \[ ] Code coverage reporting

\- \[ ] GitHub Actions CI

\- \[ ] Configuration file support



\---



\## Learning Objectives



This project was built to practice:



\- TCP/IP networking

\- Python socket programming

\- Concurrent programming

\- Network service discovery

\- Exception handling

\- CLI development

\- JSON data handling

\- Automated testing

\- Security tool development



\---



\## Author



\*\*Carlos\*\*



Cybersecurity-focused developer interested in:



\- Web Application Security

\- Penetration Testing

\- Network Security

\- Python

\- Linux

\- Security Research



\---



\## Responsible Use



This tool should only be used in environments where you have permission to perform security testing.



Appropriate environments include:



\- Personal laboratories

\- CTF environments

\- Local test environments

\- Systems you own

\- Authorized penetration tests

\- Bug bounty programs where scanning is explicitly permitted by the program scope



Do not scan systems without authorization.



\---



\## License



MIT License



Copyright (c) 2026 Carlos



Permission is hereby granted, free of charge, to any person obtaining a copy

of this software and associated documentation files, to deal in the Software

without restriction, including without limitation the rights to use, copy,

modify, merge, publish, distribute, sublicense, and/or sell copies of the

Software, and to permit persons to whom the Software is furnished to do so,

subject to the following conditions:



The above copyright notice and this permission notice shall be included in

all copies or substantial portions of the Software.



THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR

IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,

FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE

AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER

LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,

OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN

THE SOFTWARE.


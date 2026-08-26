Cloud, Security & IoT Deployment Blueprint
Part 1 Engine Reference

This deployment uses the scheduler and Banker's-Algorithm engine from Part 1 as the fixed compute core. The Part 1 engine contains the FCFS, non-preemptive SJF, SRTF, Round Robin, priority scheduling, Peterson's Algorithm, Banker's Algorithm, and paging/segmentation components. The same JOBS list and scheduling rules from Part 1 are retained.

Task 9 — Distributed Architecture and Communication Plan
Architecture Choice: Hybrid

A Hybrid architecture is selected for the three zone controllers and the central Smart City Operations dashboard.

The three zone controllers can process local sensor and scheduling work independently, while the central dashboard provides a unified operational view.

The choice is based on these criteria:
Scalability: Each zone controller can handle its own workload and additional zones can be added without moving all processing to one controller.
Fault tolerance: A temporary failure in one zone controller does not have to stop processing in the other zones.
Transparency: The central Smart City Operations dashboard provides one view of alerts, controller status, and operational information.
Reduced single point of failure: The zone controllers continue local operation even when the central dashboard is temporarily unavailable.
Data Flow A — Real-Time Public-Safety Alert

Zone Controller → HTTPS/TLS → Smart City Operations Dashboard

HTTPS is selected because the alert is time-sensitive and must provide authenticated, encrypted communication. TLS protects the public-safety message while it travels from the zone controller to the dashboard.

Data Flow B — Full-Day Sensor Log

Zone Controller → MQTT over TLS → Cloud Storage

MQTT is suitable for sensor data because it is lightweight and designed for device-to-cloud messaging. The controller can publish sensor records efficiently throughout the day, while the cloud platform stores the collected log for later analysis and archival.
Both flows ultimately connect to the Part 1 scheduler and Banker's-Algorithm engine where the relevant processing and safety decisions are performed.

Task 10 — VPC-Based Network Boundary

A single VPC is used with three logically separated subnets:

Zone-A subnet
Zone-B subnet
Zone-C subnet

Keeping the three zones inside one VPC simplifies routing and management while subnet and security-group controls provide logical isolation and customization.

The specific network-level control used to prevent Zone-A resources from being reached directly by Zone-B is a firewall/security-group rule.

The rule denies direct Zone-A-to-Zone-B traffic except for explicitly permitted service paths. The Smart City Operations dashboard may consume permitted requests through the defined application boundary, but the dashboard application itself is not the network control enforcing the boundary.

Task 11 — Network Security Objectives:
| Security objective | Specific control | How it protects the platform |
|---|---|---|
| Protect sensitive data | Encryption at rest | Encrypts stored sensor logs, job data, and configuration so stolen storage does not expose readable information. |
| Authentication | Multi-factor authentication (MFA) | Requires users to prove their identity using more than one authentication factor. |
| Authorization | IAM role-based access control | Gives operators, administrators, and auditors only the permissions required for their responsibilities. |
| Prevent cyber attacks | Web application firewall and network firewall rules | Filters malicious application traffic and blocks unauthorized network paths between zones. |
| Secure communication | TLS 1.3 | Encrypts alerts, sensor messages, and API communication while data is in transit. |
| Ensure availability | High-availability services and health monitoring | Allows services to recover or fail over when a component becomes unavailable. |

These controls protect the Part 1 scheduler, Banker's-Algorithm safety checks, zone-controller data, and Smart City Operations dashboard.

Task 12 — IAM and Data-Protection Map

 IAM Role Table

| Role | Permissions |
|---|---|
| Zone Operator | Read zone sensor data, view job status, run approved scheduling jobs, and view controller health. |
| City Dashboard Admin | Manage dashboard configuration, view alerts, manage application users, and manage approved operational settings. |
| Auditor | Read audit logs, scheduling results, security events, and reports; no permission to modify operational data. |

 Data-Protection Map

| Data state | Protection technique | Platform example |
|---|---|---|
| At rest | AES-256 encryption | The Part 1 `JOBS` list and stored sensor logs on a zone controller or cloud storage are encrypted. |
| In transit | TLS 1.3 | A public-safety alert is encrypted while travelling from a zone controller to the Smart City Operations dashboard. |
| In use | Memory isolation and least-privilege execution | The Part 1 Banker's-Algorithm safety check runs in protected application memory, and only the scheduler service can modify its working data. |

Task 13 — IoT Connectivity and Architecture Layers

Sensor and Device Types

| Sensor/device type | Communication technology | Reason |
|---|---|---|
| Traffic camera trigger | 5G | High bandwidth and low latency make 5G suitable for time-sensitive traffic and public-safety information. |
| Environmental sensor | LoRaWAN | Long range and low power consumption make LoRaWAN suitable for distributed environmental sensors. |
| Wearable public-safety device | NB-IoT | Wide-area, low-power connectivity is suitable for small periodic safety messages from wearable devices. |

 IoT Architecture Layers

| IoT layer | Platform component |
|---|---|
| Physical Environment | Roads, traffic locations, environmental measurement points, and public-safety personnel. |
| Perception/Device | Traffic cameras, environmental sensors, and wearable devices collect data. |
| Gateway | Zone controllers receive, filter, and aggregate device messages. |
| Network Communication | 5G, LoRaWAN, and NB-IoT transport data toward the platform. |
| Cloud Platform | The scheduler and Banker's-Algorithm engine from Part 1 provide the core compute and deadlock-safety processing. |
| Application | Smart City Operations dashboard displays alerts, controller status, scheduling information, and operational reports. |

The zone controllers connect the physical IoT devices to the Part 1 engine, while the Smart City Operations dashboard provides the user-facing application.

Task 14 — Threats and Mitigations

Threat 1 — Compromised IoT Device

A compromised sensor or wearable device could send false or malicious data into the platform.

Mitigation: Use device authentication, signed firmware, certificate-based identity, and network segmentation. Only authenticated devices should be allowed to communicate with the appropriate zone controller.

Threat 2 — Unauthorized Cloud Access

An attacker who obtains a user credential could attempt to access scheduling data, sensor logs, or the Smart City Operations dashboard.

Mitigation: Use MFA, least-privilege IAM roles, strong authentication policies, and audit logging. The Zone Operator, City Dashboard Admin, and Auditor roles should remain separated.

Threat 3 — Data Interception

Public-safety alerts or sensor information could be intercepted while travelling between controllers and the cloud.

Mitigation: Use TLS 1.3 for controller-to-dashboard and controller-to-cloud communication. MQTT should also operate over TLS so sensor messages are protected in transit.

 Threat 4 — Denial of Service

A large volume of malicious traffic could prevent legitimate users or controllers from reaching the dashboard.

Mitigation: Use a web application firewall, network firewall rules, rate limiting, health monitoring, and high-availability deployment. Local zone controllers should continue essential local processing when the central dashboard is unavailable.

 Deployment Summary: 
 The final platform uses a Hybrid distributed architecture with one VPC and three isolated zone subnets. Zone controllers provide local processing and connect IoT devices to the cloud. HTTPS/TLS is used for real-time public-safety alerts, while MQTT over TLS is used for full-day sensor-log ingestion.

The Part 1 scheduler and Banker's-Algorithm engine remain the fixed compute core. SRTF is the preferred production scheduling family based on the measured Part 1 waiting-time results, while Banker's Algorithm provides deadlock-safety checking. IAM, encryption, TLS, network segmentation, firewall rules, device authentication, and high-availability controls protect the resulting platform.

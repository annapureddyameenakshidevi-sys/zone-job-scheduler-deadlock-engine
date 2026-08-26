# Cloud, Security & IoT Deployment Blueprint

This blueprint deploys the **Part 1 Zone Job-Scheduler & Deadlock-Safety Engine** as the fixed compute core. The scheduler and Banker's-Algorithm engine from Part 1 are not replaced; the cloud and IoT layers provide the environment in which that exact engine runs.

## Task 9 — Distributed architecture and communication plan

### Choice: Hybrid architecture

Use a **Hybrid** architecture: each of the three zone controllers can perform local sensor collection and invoke the Part 1 scheduler/Banker's engine, while a central Smart City Operations dashboard provides a unified operational view.

Reasons:

1. **Scalability:** Zone-A, Zone-B and Zone-C can scale their controller resources independently. The central dashboard can also scale separately from zone workloads.
2. **Fault tolerance:** A temporary failure in one zone controller does not have to stop local operation in the other zones. Central services should be deployed redundantly.
3. **Transparency:** Operators get one dashboard view of jobs, alerts and status while the zones retain local processing.
4. **Reduced single point of failure:** The architecture can use multiple dashboard/API instances and replicated cloud storage rather than depending on one controller.

### Flow A — real-time public-safety alert
Communication mode: Synchronous.** The zone controller waits for an acknowledgement from the dashboard/API so that a real-time public-safety alert is confirmed as received.

`Zone Controller -> HTTPS/TLS -> Smart City Operations Dashboard`

HTTPS is selected because this is an application-level alert that needs confidentiality, integrity and authenticated server communication. HTTPS also fits dashboard/API communication and is easy to operate through standard cloud load balancers.

### Flow B — full-day sensor log archival
Communication mode: Asynchronous.** The zone controller publishes sensor-log messages without waiting for the cloud archival process to finish, which is appropriate for large, non-real-time data uploads.

`Zone Controller -> MQTT over TLS -> Cloud ingestion -> Object storage`

MQTT is selected for sensor/log delivery because it is lightweight, supports publish/subscribe messaging and works well for intermittent or bandwidth-constrained IoT connections. TLS protects the log stream.

Both flows are associated with the same Part 1 engine: the scheduler decides how local jobs are dispatched, while the Part 1 Banker's-Algorithm safety check protects resource-allocation decisions.

## Task 10 — VPC-based network boundary

Use **one VPC with three zone subnets**:

- Zone-A subnet
- Zone-B subnet
- Zone-C subnet

The single VPC provides a common routable boundary, while separate subnets provide logical segmentation and allow customized routing and security policies.

A specific network-level control is a **firewall/security-group rule that denies direct Zone-A -> Zone-B traffic**, except for explicitly approved service endpoints.

The Smart City Operations dashboard is an application consuming an API through the boundary; it is not itself the network control that enforces the cross-zone restriction.

## Task 11 — Network-security objectives and controls

| Objective | Specific control | How it protects this platform |
|---|---|---|
| Protect sensitive data | AES-256 encryption at rest | Protects sensor logs, job data and stored operational records if storage media is exposed. |
| Authentication | IAM + MFA for human operators | Prevents unauthenticated users from accessing the dashboard or zone management functions. |
| Authorization | Least-privilege IAM roles | Limits each operator to the actions required for their role. |
| Prevent cyber attacks | Network firewall/security groups + WAF | Restricts unwanted network paths and filters malicious web requests to dashboard/API endpoints. |
| Secure communication | TLS 1.3 / HTTPS / MQTT over TLS | Protects public-safety alerts and sensor logs while travelling between components. |
| Ensure availability | Multi-AZ/replicated services + health checks | Keeps dashboard and cloud services available when an instance or zone fails. |

## Task 12 — IAM and data-protection map

### IAM roles

| Role | Permissions |
|---|---|
| Zone Operator | Read zone sensor data; submit/run approved jobs; view scheduler and resource status for the assigned zone; no IAM administration. |
| City Dashboard Admin | Read all operational data; manage dashboard configuration; acknowledge alerts; manage application-level settings; no direct database superuser access. |
| Auditor | Read-only access to audit logs, scheduler results and security reports; cannot modify jobs, configuration or permissions. |

### Data states

| Data state | Protection | Concrete example |
|---|---|---|
| At rest | AES-256 encryption with managed keys | The `JOBS` list and scheduler results stored on a zone controller/cloud volume are encrypted. |
| In transit | TLS 1.3 / HTTPS / MQTT over TLS | A public-safety alert from a zone controller to the dashboard is encrypted during transmission. |
| In use | Process isolation, least privilege and protected memory | The Part 1 Banker's-Algorithm safety check executes inside the scheduler service's protected process memory and is not exposed directly to untrusted applications. |

## Task 13 — IoT connectivity and six-layer architecture

### Sensor/device choices

| Device type | Communication technology | Reason |
|---|---|---|
| Traffic camera trigger | 5G | High bandwidth and low latency are useful when sending event metadata or selected video evidence from busy roads. |
| Environmental sensor | LoRaWAN | Long range and low power fit distributed temperature, air-quality and similar sensors that send small measurements. |
| Wearable public-safety device | NB-IoT | Low-power wide-area connectivity is suitable for small periodic safety messages and broad-area coverage. |

### Six IoT architecture layers

1. **Physical Environment** — roads, vehicles, air-quality conditions, public spaces and people.
2. **Perception/Device** — traffic cameras, environmental sensors and wearable devices.
3. **Gateway** — zone controller/gateway that collects device data, validates it and forwards it to cloud services.
4. **Network Communication** — 5G, LoRaWAN, NB-IoT, HTTPS/TLS and MQTT/TLS.
5. **Cloud Platform** — **the Part 1 Zone Job-Scheduler & Deadlock-Safety Engine**, including the FCFS/SJF/SRTF/Round-Robin/Priority scheduling implementations and Banker's-Algorithm safety check.
6. **Application** — Smart City Operations dashboard, alerts, job monitoring and audit/reporting interfaces.

The Part 1 engine is explicitly the **Cloud Platform Layer** in this deployment.

## Task 14 — Threats and mitigations

### Threat 1: IoT device compromise

A compromised sensor could inject false measurements or malicious traffic.

**Mitigation:** device identity/certificates, authenticated MQTT connections, firmware updates and network segmentation so devices cannot directly reach sensitive application resources.

### Threat 2: Cloud/API attack

The public dashboard/API could be targeted by credential attacks or malicious HTTP requests.

**Mitigation:** MFA for operators, least-privilege IAM, WAF/rate limiting, input validation and centralized audit logging.

### Threat 3: Sensor-data interception

An attacker could attempt to read or alter sensor logs or public-safety alerts in transit.

**Mitigation:** TLS 1.3 for HTTPS and MQTT, certificate validation and rejection of unencrypted transport.

### Production scheduling decision

The deployment continues to use **SRTF from Part 1** as the measured production choice for this fixed workload. The Part 2 architecture therefore surrounds the existing compute core rather than replacing its scheduling or deadlock-safety algorithms.

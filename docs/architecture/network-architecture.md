
# Oilfield 001 — Network Architecture

**Document ID:** OF001-ARC-003  
**Project:** Oilfield 001 — Complete Onshore Oil & Gas Field ICS  
**Document Type:** Industrial Network Architecture Specification  
**Status:** Initial Design  
**Revision:** 0.1

---

# 1. Purpose

This document defines the proposed industrial network architecture for Oilfield 001.

It describes how the three remote production wellsites, Central Processing Facility (CPF), control room, SCADA environment, engineering workstations and OT cybersecurity monitoring systems communicate.

The network architecture will provide the communication infrastructure required for the complete simulated oilfield.

The design covers:

- Remote wellsite connectivity.
- CPF industrial network.
- Controller communication.
- SCADA connectivity.
- Engineering workstation connectivity.
- Historian connectivity.
- OT security monitoring.
- Network segmentation.
- IP addressing.
- Industrial communication protocols.
- Network availability and monitoring.

This is an independent educational network design. It does not reproduce any confidential operator network.

# 2. Network Architecture Objectives

The network must support the following objectives:

1. Connect all three remote wellsites to the central facility.
2. Provide communication between RTUs and supervisory systems.
3. Connect the CPF PLC to the SCADA environment.
4. Support industrial protocol communication.
5. Provide connectivity for operator and engineering workstations.
6. Allow selected operational data to reach the historian.
7. Provide visibility for OT cybersecurity monitoring.
8. Separate network environments according to operational and security requirements.
9. Restrict unnecessary communication between network zones.
10. Support detection of communication failures.
11. Provide a foundation for future redundancy.
12. Support testing of industrial network security scenarios.

# 3. Overall Network Architecture

Oilfield 001 will use a centralized hub-and-spoke network model for its initial design.

The three wellsites will act as remote industrial locations.

The CPF and Central Control Room will form the central network location.

## 3.1 High-Level Network Topology

```mermaid
flowchart TB

    subgraph W1["WELLSITE 01"]
        RTU1["RTU-001"]
        SW1["Field Switch 01"]
        RTU1 --- SW1
    end

    subgraph W2["WELLSITE 02"]
        RTU2["RTU-002"]
        SW2["Field Switch 02"]
        RTU2 --- SW2
    end

    subgraph W3["WELLSITE 03"]
        RTU3["RTU-003"]
        SW3["Field Switch 03"]
        RTU3 --- SW3
    end

    subgraph CENTRAL["CENTRAL FACILITY"]
        CORE["Industrial Core Switch"]
        FW["Industrial Firewall"]

        subgraph CPF["CPF CONTROL NETWORK"]
            PLC["PLC-CPF-001"]
        end

        subgraph SCADA["SCADA NETWORK"]
            SERVER["SCADA Server"]
            HMI["Operator HMI"]
            HIST["Historian"]
        end

        subgraph ENG["ENGINEERING NETWORK"]
            ENGWS["Engineering Workstation"]
        end

        subgraph SEC["SECURITY MONITORING"]
            NIDS["Network Monitoring Sensor"]
            SOC["Security Workstation"]
        end

        CORE --- FW
        FW --- PLC
        FW --- SERVER
        SERVER --- HMI
        SERVER --- HIST
        FW --- ENGWS
        FW --- NIDS
        NIDS --- SOC
    end

    SW1 --- CORE
    SW2 --- CORE
    SW3 --- CORE
```

The diagram represents logical connectivity. It does not imply that every device connects directly to one switch or that all traffic is unrestricted.

Detailed routing and firewall policies will be defined during implementation.

# 4. Network Architecture Model

The architecture will be divided into functional network areas.

| Network area | Main assets | Purpose |
|---|---|---|
| Wellsite 01 | RTU-001, field switch | Remote production monitoring |
| Wellsite 02 | RTU-002, field switch | Remote production monitoring |
| Wellsite 03 | RTU-003, field switch | Remote production monitoring |
| CPF Control | PLC-CPF-001 | Process control |
| SCADA | SCADA server, HMI | Supervisory monitoring |
| Historian | HIST-001 | Operational data storage |
| Engineering | ENG-001 | Authorized engineering activities |
| Security | NIDS-001, SOC-001 | OT cybersecurity monitoring |

# 5. Physical Network Architecture

The physical network represents the actual communication infrastructure connecting industrial facilities.

## 5.1 Remote Wellsite Connectivity

Each wellsite will have:

- One RTU.
- One field network interface.
- Associated field instrumentation.
- A communication connection to the central facility.

The proposed long-distance communication options include:

- Fiber-optic communication.
- Industrial radio communication.
- Cellular communication using an appropriately secured private connectivity arrangement.
- Other suitable industrial telecommunications infrastructure.

The initial simulation will represent the remote connections logically.

Actual communication technology selection would depend on distance, geography, availability, bandwidth, environmental conditions and operator requirements.

## 5.2 Central Facility Connectivity

The central facility will contain the main network infrastructure.

Proposed equipment:

- Managed industrial Ethernet switches.
- Routing equipment.
- Industrial firewall.
- SCADA server.
- Historian server.
- Engineering workstation.
- Operator workstation.
- OT security monitoring sensor.

## 5.3 Physical Topology

The initial design will use a hub-and-spoke topology.

Each wellsite communicates with the central facility through a defined communication path.

A future development stage may introduce redundant communication paths.

# 6. Logical Network Architecture

The logical architecture describes how devices communicate independently of their physical location.

The network will be divided into separate logical segments.

Proposed network segments:

1. Wellsite 01 Network.
2. Wellsite 02 Network.
3. Wellsite 03 Network.
4. CPF Control Network.
5. SCADA Network.
6. Engineering Network.
7. OT Security Monitoring Network.
8. Industrial DMZ (future extension).

VLANs and firewall policies will be used where appropriate to enforce these boundaries.

# 7. Network Segmentation and Security Zones

Network segmentation is important because not every industrial asset needs unrestricted access to every other asset.

The proposed security zones are:

## 7.1 Wellsite Network Zones

Each wellsite will have its own logical network.

This allows the communication of one wellsite to be distinguished from another.

## 7.2 CPF Control Zone

Contains the CPF process controller and associated control infrastructure.

Access will be restricted to the communication required for process operation and authorized engineering activities.

## 7.3 SCADA Zone

Contains supervisory systems responsible for collecting and displaying operational information.

## 7.4 Engineering Zone

Contains authorized engineering workstations.

Access to controller configuration interfaces will be restricted.

## 7.5 Security Monitoring Zone

Contains OT monitoring and security analysis components.

The monitoring system will primarily observe industrial network traffic.

## 7.6 Industrial DMZ

An Industrial Demilitarized Zone may be introduced when external enterprise connectivity is simulated.

It will provide a controlled boundary between industrial and external information environments.

The initial project does not require an Internet connection to the control network.

# 8. IP Addressing Plan

Oilfield 001 will use private IPv4 addressing.

The proposed addressing scheme uses the 10.10.0.0/16 private address space.

All addresses below are illustrative project allocations.

| Network | VLAN ID | Subnet | Purpose |
|---|---:|---|---|
| Wellsite 01 | 101 | 10.10.10.0/24 | RTU-001 and field network |
| Wellsite 02 | 102 | 10.10.20.0/24 | RTU-002 and field network |
| Wellsite 03 | 103 | 10.10.30.0/24 | RTU-003 and field network |
| CPF Control | 110 | 10.10.40.0/24 | CPF PLC network |
| SCADA | 120 | 10.10.50.0/24 | SCADA and HMI |
| Historian | 130 | 10.10.60.0/24 | Historical data services |
| Engineering | 140 | 10.10.70.0/24 | Engineering workstations |
| Security Monitoring | 150 | 10.10.80.0/24 | OT security monitoring |
| Industrial DMZ | 160 | 10.10.90.0/24 | Future controlled external exchange |

## 8.1 Example Device Addressing

| Device | Proposed IP address |
|---|---|
| RTU-001 | 10.10.10.10 |
| RTU-002 | 10.10.20.10 |
| RTU-003 | 10.10.30.10 |
| PLC-CPF-001 | 10.10.40.10 |
| SCADA-001 | 10.10.50.10 |
| HMI-001 | 10.10.50.20 |
| HIST-001 | 10.10.60.10 |
| ENG-001 | 10.10.70.10 |
| NIDS-001 | 10.10.80.10 |
| SOC-001 | 10.10.80.20 |

These addresses are reserved for the proposed logical design. They will be finalized when the simulation topology is implemented.

# 9. Network Devices

The network will contain the following device categories.

## 9.1 Industrial Ethernet Switches

Purpose:

- Connect industrial network devices.
- Forward Ethernet traffic.
- Support logical network segmentation.
- Provide network status information.

## 9.2 Routers

Purpose:

- Connect separate IP networks.
- Route traffic between approved network segments.
- Support defined communication paths.

## 9.3 Industrial Firewalls

Purpose:

- Control traffic between network zones.
- Restrict unauthorized connections.
- Enforce approved communication policies.
- Record relevant network events.

## 9.4 Network Monitoring Sensors

Purpose:

- Observe industrial traffic.
- Identify connected devices.
- Identify industrial protocols.
- Detect suspicious communication.
- Generate security events.

# 10. Industrial Communication Protocols

The network will support selected industrial communication protocols.

| Protocol | Port | Purpose |
|---|---:|---|
| Modbus TCP | TCP 502 | Industrial controller communication |
| OPC UA | TCP 4840 | Industrial data exchange |
| HTTPS | TCP 443 | Secure web-based services |
| SSH | TCP 22 | Authorized administrative access |
| DNS | TCP/UDP 53 | Name resolution where required |
| NTP | UDP 123 | Time synchronization |
| Syslog | UDP 514 / TCP 6514 | Security and system logging |

Ports are typical defaults, not blanket authorization. Actual ports, directions and endpoints must be verified against the software configuration.

Modbus TCP communication will be used in the initial educational implementation.

OPC UA may be introduced as an additional integration technology.

# 11. Communication Matrix

Communication will be restricted according to operational requirements.

| Source | Destination | Communication | Purpose |
|---|---|---|---|
| RTU-001 | SCADA-001 | Approved industrial protocol | Wellsite 01 data |
| RTU-002 | SCADA-001 | Approved industrial protocol | Wellsite 02 data |
| RTU-003 | SCADA-001 | Approved industrial protocol | Wellsite 03 data |
| PLC-CPF-001 | SCADA-001 | Approved industrial protocol | CPF process data |
| SCADA-001 | HIST-001 | Approved data interface | Historical records |
| HMI-001 | SCADA-001 | SCADA application | Operator visualization |
| ENG-001 | Controllers | Authorized engineering interface | Maintenance and configuration |
| NIDS-001 | Network traffic | Passive observation | OT network monitoring |
| Security systems | LOG-001 | Approved logging interface | Security event recording |

The final communication matrix will specify source IP, destination IP, protocol, port, direction and business justification.

# 12. Remote Wellsite Communication

The three wellsites are remote industrial locations.

Their operational data must reach the central supervisory environment.

The expected communication flow is:

1. Field instruments generate measurement signals.
2. The wellsite RTU acquires the measurements.
3. The RTU makes the assigned operational data available.
4. The remote communication link transports approved data.
5. The central network receives the communication.
6. SCADA displays the operational values.

Communication-loss conditions will be monitored.

The simulation will demonstrate how unavailable wellsite data is identified by the central system.

# 13. Network Access Control

Network access will be restricted according to operational requirements.

The design will consider:

- Device identity.
- Source and destination addresses.
- Required communication protocols.
- Required ports.
- User authorization.
- Administrative access.
- Logging of network activity.

Unnecessary communication between industrial network zones will be denied.

# 14. Firewall Architecture

Firewalls will be placed at defined boundaries between network zones.

The initial design will consider:

- Wellsite network boundaries.
- CPF control network boundaries.
- SCADA network boundaries.
- Engineering access boundaries.
- Security monitoring boundaries.
- Future Industrial DMZ boundaries.

Firewall rules will follow a default-deny approach where practical.

Only documented and required traffic will be permitted.

The detailed firewall rulebase will be maintained separately as an implementation artifact.

# 15. Remote Access Architecture

Remote access to Oilfield 001 will be controlled.

The proposed model includes:

- Authorized users.
- Authentication.
- Restricted access paths.
- Time-limited sessions where supported.
- Session logging.
- Controlled engineering access.

Future remote maintenance scenarios will be demonstrated through the educational environment.

No direct unrestricted Internet access to industrial controllers will be implemented.

# 16. Network Monitoring and Visibility

The network monitoring system will provide visibility into industrial communications.

The monitoring environment will identify:

1. Active network devices.
2. IP addresses.
3. MAC addresses.
4. Industrial communication protocols.
5. Source and destination relationships.
6. Unexpected communication.
7. Connection failures.
8. Abnormal traffic patterns.

Monitoring will use passive traffic observation wherever possible.

Network monitoring will be integrated with the OT cybersecurity architecture.

# 17. Redundancy and Network Availability

Industrial networks must be designed with availability in mind.

Oilfield 001 will study:

- Redundant network links.
- Redundant switches.
- Alternative communication paths.
- Network failover.
- Communication-loss detection.
- Recovery after network interruptions.

The first implementation will use a simpler topology.

Redundancy will be introduced as a later development milestone.

# 18. Time Synchronization

Accurate time is important for correlating process events and security logs.

The simulation will use a common time source where practical.

The design will consider:

- Consistent timestamps.
- Controller time.
- SCADA time.
- Historian time.
- Security monitoring time.
- Event correlation.

NTP will be evaluated for time synchronization in the simulated environment.

# 19. Network Failure Scenarios

The following network scenarios will be tested.

| Scenario | Expected result |
|---|---|
| Wellsite 01 communication loss | Wellsite 01 data becomes unavailable and an alarm is generated |
| Wellsite 02 communication loss | Wellsite 02 data becomes unavailable and an alarm is generated |
| Wellsite 03 communication loss | Wellsite 03 data becomes unavailable and an alarm is generated |
| CPF PLC communication loss | CPF communication failure is identified |
| SCADA server unavailable | Supervisory monitoring becomes unavailable |
| Firewall blocks traffic | Denied communication is recorded |
| Unknown device connects | Asset discovery or security alert is generated |
| Network link recovery | Communication restoration is recorded |

# 20. Industrial Network References - (NOT AFFILIATED WITH THE ORGANIZATION OR ACTUAL PROJECT - USING IT ONLY FOR REFERENCE PURPOSES)

## 20.1 Saudi Aramco — Khursaniyah Permanent Communications System

**Location:** Khursaniyah, Saudi Arabia.

ABB publicly describes a telecommunications infrastructure project for Saudi Aramco's Khursaniyah facilities.

The published project profile describes:

- Remote RTU buildings.
- Fibre-optic infrastructure.
- Copper distribution.
- Switches and routers.
- Firewalls.
- Long-distance communication infrastructure.
- Connections to the wider Saudi Aramco telecommunications network.

The project is a useful regional reference for understanding how geographically distributed oil and gas facilities require telecommunications infrastructure.

Reference:

https://library.e.abb.com/public/680d213e1a7f437b94acc2c8deec0371/Telecommunications%20for%20oil%20and%20gas.pdf


# 21. Engineering Assumptions

The initial network architecture is based on the following assumptions:

1. Oilfield 001 is an educational simulation.
2. Three remote wellsites are included.
3. Each wellsite has a logical RTU.
4. The CPF has a logical process PLC.
5. The central facility hosts SCADA and historian services.
6. Private IPv4 addresses will be used.
7. Network segmentation will be implemented.
8. Industrial communication will use selected protocols.
9. Security monitoring will observe relevant network traffic.
10. Redundancy will be introduced progressively.
11. Network security policies will be tested in an isolated environment.
12. No real industrial network will be connected to the simulation.

# 22. Future Development

The following activities remain:

- Create the network topology.
- Finalize the IP addressing register.
- Implement logical network segments.
- Configure industrial switches or virtual equivalents.
- Implement controller communication.
- Configure Modbus TCP communication.
- Integrate SCADA communication.
- Implement network monitoring.
- Develop firewall policies.
- Test network failure scenarios.
- Integrate OT security detection.



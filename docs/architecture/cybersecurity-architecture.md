
# Oilfield 001 — OT Cybersecurity Architecture
 
**Project:** Oilfield 001 — Complete Onshore Oil & Gas Field ICS  
**Document Type:** Cybersecurity Architecture Specification  
**Status:** Initial Design  
**Revision:** 0.1

---

# 1. Purpose

This document defines the proposed Operational Technology (OT) cybersecurity architecture for Oilfield 001.

The purpose is to protect the simulated industrial control environment by providing visibility, controlled communication, access management, security monitoring and incident investigation capabilities.

The architecture covers:

- Three remote production wellsites.
- Remote Terminal Units (RTUs).
- CPF process PLC.
- Industrial communication infrastructure.
- SCADA and HMI.
- Historian.
- Engineering workstation.
- Operator workstation.
- OT cybersecurity monitoring environment.

Oilfield 001 is an independent educational simulation and is not an official operator cybersecurity architecture.

# 2. Cybersecurity Objectives

The cybersecurity architecture aims to:

1. Identify industrial assets and communication relationships.
2. Protect industrial control systems from unauthorized access.
3. Separate industrial network environments.
4. Monitor industrial network communications.
5. Identify suspicious network activity.
6. Detect unauthorized communication attempts.
7. Record security-relevant events.
8. Support investigation of security incidents.
9. Protect controller and system configurations.
10. Maintain the availability and integrity of the simulated industrial environment.

# 3. Security Architecture Overview

The cybersecurity environment will be integrated with the Oilfield 001 ICS.

The proposed security architecture includes:

- OT asset inventory.
- Network segmentation.
- Firewall boundaries.
- Secure remote access concepts.
- Identity and access management.
- Passive network monitoring.
- Industrial protocol inspection.
- Security event logging.
- Threat detection.
- Incident response.

The security monitoring environment will observe industrial operations without directly interfering with process control.

# 4. Industrial Asset Inventory

The security environment will maintain an inventory of industrial assets.

## 4.1 Wellsite Assets

| Asset | Description |
|---|---|
| RTU-001 | Wellsite 01 controller |
| RTU-002 | Wellsite 02 controller |
| RTU-003 | Wellsite 03 controller |

## 4.2 CPF Assets

| Asset | Description |
|---|---|
| PLC-CPF-001 | CPF process controller |
| CPF Instruments | Process instrumentation |
| Industrial Switches | Industrial network connectivity |

## 4.3 Supervisory Assets

| Asset | Description |
|---|---|
| SCADA-001 | SCADA server |
| HMI-001 | Operator workstation |
| HIST-001 | Historian |
| ENG-001 | Engineering workstation |

## 4.4 Security Assets

| Asset | Description |
|---|---|
| SOC-001 | OT security monitoring workstation |
| NIDS-001 | Network intrusion detection sensor |
| LOG-001 | Security logging component |

These are proposed logical asset identifiers. Actual IP addresses and device implementations will be defined later.

# 5. Network Security Zones

Oilfield 001 will use a segmented industrial network architecture.

Proposed zones:

## 5.1 Wellsite Zone

Contains remote wellsite RTUs and associated industrial communication equipment.

## 5.2 CPF Control Zone

Contains the CPF process PLC and associated control equipment.

## 5.3 SCADA Zone

Contains supervisory servers and operator HMI systems.

## 5.4 Engineering Zone

Contains authorized engineering workstations used for controller configuration and maintenance.

## 5.5 OT Security Monitoring Zone

Contains security monitoring and logging components.

## 5.6 Industrial DMZ

A future extension may include an Industrial Demilitarized Zone (IDMZ) for controlled information exchange between OT and external enterprise environments.

# 6. Network Segmentation

Network segmentation will separate industrial assets according to their operational roles.

The design will establish:

- Wellsite communication boundaries.
- CPF control boundaries.
- SCADA access boundaries.
- Engineering access boundaries.
- Security monitoring access boundaries.

Only explicitly required communication will be permitted between zones.

Network segmentation will be documented in:

`docs/architecture/network-architecture.md`

# 7. Industrial Firewall Architecture

Firewalls will be used to control communication between defined security zones.

The future implementation will consider:

- Source and destination restrictions.
- Protocol restrictions.
- Port restrictions.
- Administrative access restrictions.
- Logging of permitted and denied connections.

Firewall configurations will be designed according to the communication requirements of the simulation.

# 8. Secure Remote Access

Remote access to industrial systems is a significant security consideration.

The proposed security model will include:

- Authorized user identification.
- Authentication.
- Role-based permissions.
- Restricted access to industrial assets.
- Session logging.
- Time-limited access concepts.
- Controlled engineering access.

No unrestricted direct remote access to industrial controllers will be assumed.

# 9. Identity and Access Management

The project will implement logical user roles.

## 9.1 Operator

Permissions:

- View process information.
- Monitor equipment.
- Acknowledge alarms.
- Issue permitted supervisory commands.

## 9.2 Engineer

Permissions:

- Access engineering tools.
- Review controller configurations.
- Perform authorized configuration activities in the simulation.

## 9.3 Security Analyst

Permissions:

- Review security alerts.
- Monitor network traffic.
- Investigate security events.
- Review security logs.

## 9.4 Administrator

Permissions:

- Manage simulated system configuration.
- Manage user roles.
- Maintain security components.

# 10. OT Network Monitoring

The cybersecurity environment will monitor network communications between industrial assets.

The monitoring solution will aim to identify:

- Connected industrial devices.
- Communication relationships.
- Protocol usage.
- Unexpected connections.
- Unusual communication patterns.
- Communication failures.
- Suspicious activity.

Monitoring will primarily use passive observation of simulated industrial network traffic.

# 11. Industrial Protocol Security

The project will study and monitor industrial protocols.

Initial protocol scope:

| Protocol | Security consideration |
|---|---|
| Modbus TCP | Traditional Modbus TCP does not provide built-in authentication or encryption |
| Modbus RTU | Serial communication security and physical access considerations |
| OPC UA | Authentication, encryption and certificate management capabilities |
| TCP/IP | General network communication monitoring |

Protocol-specific security controls will be implemented according to actual protocol capabilities.

# 12. Threat Detection

The OT monitoring environment will identify selected suspicious behaviours.

Proposed detection scenarios:

1. Unknown device communicating with a controller.
2. Unexpected Modbus communication.
3. Unusual connection attempts.
4. Unexpected engineering workstation activity.
5. Communication with an unauthorized destination.
6. Repeated failed connection attempts.
7. Unexpected protocol usage.
8. Unusual changes in communication patterns.

Detection rules will be developed and tested using simulated network traffic.

# 13. Security Logging

Security-relevant events will be recorded.

Examples include:

- New asset discovery.
- Unknown device detection.
- Connection attempts.
- Firewall-denied connections.
- Authentication failures.
- Configuration changes.
- Security alerts.
- Communication interruptions.

Logs will support event investigation and incident reconstruction.

# 14. Vulnerability Management

The project will demonstrate basic vulnerability management processes.

Activities include:

- Asset identification.
- Software and firmware inventory.
- Identification of known vulnerabilities.
- Risk assessment.
- Patch and mitigation planning.
- Documentation of unresolved risks.

Testing will take place only within the controlled educational environment.

# 15. Incident Response

The project will implement an educational incident response workflow.

Proposed stages:

1. Detection.
2. Alert generation.
3. Initial investigation.
4. Asset identification.
5. Event analysis.
6. Containment planning.
7. Recovery planning.
8. Post-incident documentation.

Any response affecting process control will require an explicit safety and operational review.

# 16. Backup and Recovery

The security architecture will consider the protection of:

- Controller configurations.
- SCADA configurations.
- Historian data.
- Security monitoring configurations.
- Project source code.
- System documentation.

Recovery scenarios will be tested in the simulation.

# 17. Endpoint Security

The project will consider endpoint protection for:

- Engineering workstations.
- Operator workstations.
- SCADA servers.
- Historian servers.
- Security monitoring workstations.

Security measures will include controlled access, configuration management, logging and appropriate software restrictions.

# 18. Security Testing

The project will test the effectiveness of implemented security controls.

Proposed test scenarios:

| Test | Expected result |
|---|---|
| Unknown simulated device | Asset discovery alert |
| Unauthorized connection | Security alert or blocked connection |
| Unexpected protocol | Protocol anomaly alert |
| Communication interruption | Connectivity alert |
| Failed authentication | Authentication event recorded |
| Unusual network traffic | Detection rule generates an alert |

All testing will be conducted in the isolated educational simulation.

# 19. Standards and Reference Frameworks

The following public frameworks will guide the project:

- IEC 62443 — Industrial automation and control system security.
- NIST SP 800-82 — Guide to Operational Technology Security.
- MITRE ATT&CK for ICS — Industrial threat behaviour knowledge base.

The project will use these frameworks as engineering references, not claim formal compliance or certification.

# 20. Gulf Industrial Reference Context

Publicly available information about Gulf industrial environments will be used for educational reference.

Potential reference organisations include:

- Saudi Aramco.
- SABIC.

Only permitted public materials will be used.

No proprietary or confidential industrial architecture will be reproduced.

# 21. Engineering Assumptions

1. Oilfield 001 is a simulated industrial environment.
2. All controllers and industrial devices are educational implementations.
3. Security monitoring will observe the simulated network.
4. Network segmentation will be progressively implemented.
5. Security detection will be based on observable events.
6. Remote access will be restricted by design.
7. Real industrial safety systems will not be controlled.
8. Security testing will occur in an isolated environment.

# 22. Future Development

Planned implementation:

- Asset discovery.
- Industrial network monitoring.
- Protocol-aware detection.
- Network segmentation.
- Firewall policy simulation.
- Identity and access management.
- Security logging.
- Alert management.
- Incident investigation.
- Security dashboard integration.


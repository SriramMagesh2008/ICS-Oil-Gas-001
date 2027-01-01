
# OILFIELD 001
## Complete Oil & Gas Field Industrial Control System (ICS)

**An educational engineering project focused on Oil & Gas production operations, industrial automation, supervisory control, industrial networking, and Operational Technology (OT) cybersecurity.**

---

## 1. Project Overview

Oilfield 001 is a software-based simulation of a complete onshore Oil & Gas production field consisting of three remote production wellsites, a gathering system, a Central Processing Facility (CPF), and a Central Control Room (CCR).

The project aims to reproduce the major engineering concepts found in industrial production environments by integrating process simulation, field instrumentation, remote monitoring, programmable controllers, supervisory control systems, industrial communication networks, and OT cybersecurity monitoring.

The system will be developed incrementally, with each component designed and implemented after understanding its real-world industrial purpose.

This is not simply a dashboard or a collection of independent Python scripts. It is intended to be a modular representation of an interconnected industrial environment.

### Primary Objectives

- Understand the architecture and operation of an Oil & Gas production field.
- Simulate production wellsites and industrial process equipment.
- Understand field instrumentation and industrial measurement systems.
- Implement PLC and RTU concepts.
- Develop an industrial communication environment.
- Build supervisory monitoring through SCADA and HMI.
- Implement process alarms, events, and historical data collection.
- Design an OT network architecture.
- Implement OT asset monitoring and cybersecurity detection.
- Develop practical engineering documentation and testing procedures.

---

## 2. Industrial Environment

The simulated environment represents an onshore Oil & Gas production field.

The field consists of three independent production wellsites connected to a central gathering network.

Production from the wellsites is transported through gathering pipelines towards the Central Processing Facility.

The CPF receives the production stream and performs initial separation of oil, gas, and produced water.

The entire environment is monitored through a Central Control Room.

### Field Configuration

| Component | Quantity |
|---|---:|
| Production Wellsites | 3 |
| Central Gathering System | 1 |
| Production Manifold | 1 |
| Central Processing Facility | 1 |
| Central Control Room | 1 |
| SCADA Environment | 1 |
| Historian Environment | 1 |
| OT Security Monitoring Environment | 1 |

These quantities describe the initial educational simulation scope, not a specification for a real facility.

---

## 3. Physical Process Architecture

### 3.1 Production Wellsites

The field contains three production wellsites:

- Wellsite 01
- Wellsite 02
- Wellsite 03

Each wellsite represents an independent oil production location.

The simulated wellsite environment will include:

- Wellhead equipment
- Christmas tree
- Production flowline
- Choke valve
- Pressure measurement
- Temperature measurement
- Flow measurement
- Valve status monitoring
- Remote monitoring and control

Each wellsite will have its own simulated operating conditions and instrumentation.

### 3.2 Gathering System

The gathering system transports production from the individual wellsites towards the central processing facility.

Its simulated components include:

- Individual well production flowlines
- Gathering pipelines
- Isolation valves
- Production routing
- Manifold connections
- Pressure and flow monitoring

### 3.3 Production Manifold

The production manifold represents the piping arrangement used to collect and route production from multiple wells.

The simulation will represent:

- Individual well connections
- Production routing
- Valve status
- Flow monitoring
- Well isolation concepts
- Test-routing concepts

### 3.4 Central Processing Facility (CPF)

The Central Processing Facility receives production from the gathering network.

The initial process scope includes a three-phase separator.

The separator will represent the separation of:

1. Crude oil
2. Natural gas
3. Produced water

Process variables will include:

- Separator pressure
- Liquid level
- Oil-water interface level
- Inlet flow
- Outlet flow
- Temperature
- Equipment and valve status

The project may later include additional processing equipment as the simulation develops.

---

## 4. Field Instrumentation

Instrumentation represents the interface between the physical industrial process and its control systems.

The initial instrumentation environment will include the following categories.

### Pressure Instruments

- Pressure Transmitters (PT)
- Pressure indicators
- Pressure monitoring points

### Temperature Instruments

- Temperature Transmitters (TT)
- Temperature indicators
- Process temperature monitoring

### Flow Instruments

- Flow Transmitters (FT)
- Flow measurement points
- Production flow monitoring

### Level Instruments

- Level Transmitters (LT)
- Level indicators
- Separator level measurement

### Valves and Actuators

- Control valves
- Isolation valves
- Valve position feedback
- Open/close status
- Simulated actuator behaviour

Instrumentation will be represented through simulated process signals and engineering units.

Where appropriate, the project will distinguish between a sensor, transmitter, controller input, actuator command, and actual equipment feedback.

---

## 5. Control System Architecture

The project will represent local and supervisory control functions.

### 5.1 Remote Terminal Units (RTUs)

RTUs will represent remote field monitoring and control equipment installed at production wellsites.

Their simulated responsibilities include:

- Collecting field measurements
- Monitoring equipment status
- Communicating with central systems
- Representing remote I/O
- Supporting local control functions where configured

### 5.2 Programmable Logic Controllers (PLCs)

PLCs will represent industrial controllers responsible for executing programmed control logic.

The project will explore:

- Digital inputs and outputs
- Analog inputs and outputs
- Process monitoring
- Control logic
- Equipment sequencing
- Alarm conditions
- Interlock concepts
- Controller communication

The project will distinguish between process control functions and independent safety functions.

### 5.3 Safety Instrumented System (SIS)

A separate educational section will explain the purpose and architecture of Safety Instrumented Systems.

Topics will include:

- Safety instrumented functions
- Sensors, logic solvers, and final elements
- Independent safety protection
- Safety lifecycle concepts
- Difference between basic process control and safety protection

Any SIS implementation in this project will be a non-safety-rated educational demonstration.

---

## 6. SCADA and HMI Environment

### 6.1 Supervisory Control and Data Acquisition (SCADA)

The SCADA environment will provide supervisory monitoring of the simulated oilfield.

Planned functionality includes:

- Monitoring multiple wellsites
- Displaying production measurements
- Monitoring equipment conditions
- Displaying process alarms
- Collecting operational events
- Supervisory commands in the simulated environment
- Historical process data

### 6.2 Human-Machine Interface (HMI)

The HMI will represent the operator interface.

Planned screens include:

- Oilfield overview
- Wellsite 01 overview
- Wellsite 02 overview
- Wellsite 03 overview
- Production manifold overview
- Central Processing Facility overview
- Separator monitoring
- Alarm display
- Historical trends

The interface will distinguish measurement values, equipment status, alarms, and operator commands.

### 6.3 Historian

The historian will represent the collection and storage of historical process data.

It will support:

- Process variable history
- Pressure trends
- Temperature trends
- Flow trends
- Equipment status history
- Alarm and event records

---

## 7. Industrial Communication Architecture

The project will explore communication between field devices, remote controllers, central controllers, SCADA, and monitoring systems.

Initial communication technologies to study and simulate include:

- Modbus TCP
- Modbus RTU concepts
- OPC UA
- Industrial Ethernet
- TCP/IP networking
- Remote telemetry concepts

The project will distinguish between process measurements, controller communications, supervisory communications, and security monitoring traffic.

Communication protocols will be introduced incrementally after their operation and purpose are understood.

---

## 8. OT Network Architecture

The OT network will represent the communication infrastructure connecting the remote wellsites and central processing facility to the central control environment.

Planned network components include:

- Remote wellsite networks
- RTU communication endpoints
- Central facility control network
- SCADA servers
- Operator workstations
- Engineering workstation concepts
- Historian environment
- Industrial network switches
- Firewalls
- Security monitoring infrastructure

### Network Security Concepts

- Network segmentation
- Industrial DMZ concepts
- Controlled communication paths
- Access restrictions
- Network visibility
- Asset identification
- Traffic monitoring

The final topology will be documented with network diagrams and communication-flow descriptions.

---

## 9. OT Cybersecurity

Cybersecurity will be an integrated part of the project rather than an unrelated add-on.

The security environment will focus on monitoring and protecting the simulated industrial network.

### 9.1 Asset Inventory

Identify and document:

- PLCs
- RTUs
- SCADA servers
- HMI workstations
- Engineering workstations
- Network devices
- Industrial communication endpoints

### 9.2 Network Monitoring

Monitor simulated industrial network traffic and communication behaviour.

### 9.3 Security Detection

Explore detection of:

- Unexpected communication
- Unusual device activity
- Unauthorized access attempts
- Abnormal network behaviour
- Unexpected controller communication
- Suspicious configuration changes

### 9.4 Access Control

Represent controlled access to industrial systems through:

- User roles
- Authentication concepts
- Authorization
- Session logging
- Administrative activity tracking

### 9.5 Logging and Incident Response

Implement security event collection, event analysis, alerting, and educational incident investigation workflows.

All cybersecurity experiments will be performed within an isolated simulation environment.

---

## 10. Software Architecture

The project will follow a modular architecture.

Each major subsystem will have its own responsibility.

| Module | Responsibility |
|---|---|
| Process | Represents the oilfield and production process |
| Instrumentation | Simulates industrial measurements and equipment signals |
| Controllers | Represents PLC and RTU behaviour |
| Communications | Implements industrial communication |
| SCADA | Provides supervisory monitoring |
| Networking | Represents OT network infrastructure |
| Cybersecurity | Monitors and analyses security events |
| Tests | Verifies individual modules and integration |

The process simulation will remain logically separated from the HMI and cybersecurity components.

This separation will allow individual subsystems to be developed, tested, and improved independently.

---

## 11. Technology Stack

The following technologies are planned for the project.

| Technology | Intended Use |
|---|---|
| Python | Process and device simulation |
| OpenPLC | PLC simulation and control concepts |
| Modbus TCP | Industrial communication |
| Node-RED | HMI and dashboard development |
| OPC UA | Industrial interoperability concepts |
| Wireshark | Network traffic analysis |
| Git | Version control |
| GitHub | Source code and documentation |
| Pytest | Software testing |

Technologies will be introduced as required. The final implementation may evolve as engineering requirements become clearer.

---

## 12. Development Roadmap

Development will proceed through the following stages.

### Phase 01 — Project Foundation
- Establish repository structure.
- Write engineering documentation.
- Define the initial system architecture.
- Establish development conventions.

### Phase 02 — Oilfield Process Simulation
- Develop Wellsite 01.
- Develop Wellsite 02.
- Develop Wellsite 03.
- Represent production variables.
- Model wellsite operating conditions.

### Phase 03 — Instrumentation
- Simulate pressure transmitters.
- Simulate temperature transmitters.
- Simulate flow transmitters.
- Represent valve commands and feedback.
- Establish instrument data structures.

### Phase 04 — Controllers
- Understand PLC architecture.
- Implement RTU concepts.
- Develop control logic.
- Represent digital and analog I/O.
- Implement educational interlock demonstrations.

### Phase 05 — Gathering System and CPF
- Connect simulated wellsites.
- Develop the gathering system.
- Represent manifold routing.
- Simulate three-phase separation.
- Monitor processing conditions.

### Phase 06 — Industrial Communication
- Implement Modbus TCP communication.
- Explore OPC UA.
- Connect remote controllers.
- Validate communication between subsystems.

### Phase 07 — SCADA and HMI
- Develop oilfield overview screens.
- Create individual wellsite screens.
- Develop CPF monitoring.
- Implement alarms and trends.
- Integrate historical data.

### Phase 08 — OT Networking
- Design network topology.
- Establish simulated network segments.
- Represent communication paths.
- Document network boundaries.

### Phase 09 — OT Cybersecurity
- Develop asset inventory.
- Implement network monitoring.
- Develop detection logic.
- Implement security logging.
- Create incident investigation workflows.

### Phase 10 — Integration and Testing
- Integrate the subsystems.
- Perform functional testing.
- Perform communication testing.
- Perform security testing.
- Improve documentation.

### Phase 11 — Final Engineering Documentation
- Finalize architecture diagrams.
- Document operating scenarios.
- Document system limitations.
- Prepare project demonstrations.
- Publish the completed educational project.

---

## 13. Engineering Documentation

Detailed engineering documentation will be maintained in the `docs/` directory.

Expected documentation includes:

- System Architecture
- Physical Architecture
- Control Architecture
- Network Architecture
- Process Description
- Instrumentation List
- Control Philosophy
- Alarm Philosophy
- Data Flow
- Cybersecurity Architecture
- Operating Scenarios

Diagrams and technical explanations will accompany the implementation.

---

## 14. Project Safety and Limitations

Oilfield 001 is strictly an educational software simulation.

It is not an industrial control product and is not approved for deployment in an actual Oil & Gas production facility.

The project will not connect to live PLCs, RTUs, field instruments, or production equipment.

Control logic and interlock demonstrations are not safety-certified.

All network and cybersecurity experiments must remain within an isolated and authorized laboratory environment.

Real industrial safety, operational procedures, and engineering standards must be independently followed in actual facilities.

---

## 15. Project Philosophy

Oilfield 001 follows five engineering principles:

1. Understand the industrial process before implementing it.
2. Design the architecture before writing the code.
3. Develop each subsystem independently.
4. Document engineering decisions and assumptions.
5. Validate functionality through testing.

The objective is not merely to produce working software.

The objective is to understand how an interconnected Oil & Gas Industrial Control System operates, how its components communicate, and how its OT environment can be monitored and protected.

---

## Project Status

**Current Stage:** Repository Foundation

**Environment:** Educational Oil & Gas Field Simulation

**Field Configuration:** Three Production Wellsites

**Development Approach:** Learn → Design → Implement → Test → Document

---

*Oilfield 001 — Understanding Industrial Systems Through Engineering.*

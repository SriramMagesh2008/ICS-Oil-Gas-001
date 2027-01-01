
# Oilfield 001 — Control System Architecture

**Project:** Oilfield 001 — Complete Onshore Oil & Gas Field ICS Understanding 
**Document Type:** Engineering Architecture Specification  
**Status:** Initial Design  
**Revision:** 0.1

---

# 1. Purpose

This document defines the proposed industrial control system architecture for Oilfield 001.

The architecture describes how field equipment, instrumentation, controllers, industrial communication networks, supervisory systems and operators interact to monitor and control the simulated oil and gas production facility.

The objective is to develop an integrated educational Industrial Control System (ICS) representing a realistic onshore oil and gas production environment.

The design covers:

- Three remote production wellsites.
- Gathering and production manifold facilities.
- Central Processing Facility (CPF).
- Field instrumentation.
- Remote Terminal Units (RTUs).
- Programmable Logic Controllers (PLCs).
- Supervisory Control and Data Acquisition (SCADA).
- Human Machine Interface (HMI).
- Historian and operational data.
- Emergency Shutdown System (ESD) concepts.
- Industrial communication infrastructure.
- OT cybersecurity monitoring.

This is an independent educational engineering project. It is not an official Saudi Aramco, ADNOC or other operator engineering design.

# 2. Control System Objectives

The control system is designed to achieve the following objectives:

1. Monitor production conditions at all three wellsites.
2. Acquire pressure, temperature, flow and level measurements.
3. Monitor the status of field valves and equipment.
4. Provide local control functionality where appropriate.
5. Transmit operational data from remote wellsites to the CPF/control room.
6. Monitor CPF processing operations.
7. Provide operators with centralized process visualization.
8. Generate alarms when operating conditions require attention.
9. Maintain operational records and historical trends.
10. Provide a defined interface for OT cybersecurity monitoring.

# 3. Overall Control System Architecture

Oilfield 001 will use a distributed industrial control architecture.

The proposed architecture consists of five functional layers:

| Layer | Description |
|---|---|
| Field Layer | Sensors, transmitters, valves and actuators |
| Control Layer | RTUs and PLC-based controllers |
| Supervisory Layer | SCADA and HMI |
| Information Layer | Historian and operational reporting |
| Security Monitoring Layer | OT asset monitoring and security detection |

## 3.1 High-Level Architecture

```mermaid
flowchart TB

    subgraph FIELD["FIELD LAYER"]
        W1["Wellsite 01<br/>Instruments and Valves"]
        W2["Wellsite 02<br/>Instruments and Valves"]
        W3["Wellsite 03<br/>Instruments and Valves"]
        CPF["CPF Instruments<br/>and Equipment"]
    end

    subgraph CONTROL["CONTROL LAYER"]
        R1["Wellsite 01 RTU"]
        R2["Wellsite 02 RTU"]
        R3["Wellsite 03 RTU"]
        PLC["CPF Process PLC"]
    end

    subgraph NETWORK["INDUSTRIAL NETWORK"]
        NET["Industrial Communication Infrastructure"]
    end

    subgraph SUPERVISORY["SUPERVISORY LAYER"]
        SCADA["SCADA Server"]
        HMI["Operator HMI"]
        ENG["Engineering Workstation"]
    end

    subgraph DATA["INFORMATION LAYER"]
        HIST["Historian"]
    end

    subgraph SECURITY["SECURITY MONITORING"]
        SOC["OT Security Monitoring"]
    end

    W1 <--> R1
    W2 <--> R2
    W3 <--> R3
    CPF <--> PLC

    R1 <--> NET
    R2 <--> NET
    R3 <--> NET
    PLC <--> NET

    NET <--> SCADA
    SCADA <--> HMI
    SCADA <--> HIST
    ENG <--> CONTROL

    NET -.-> SOC
    CONTROL -.-> SOC
```

**Note:** This is the proposed functional architecture, not a completed network design. Physical connections, communication paths, redundancy and security boundaries will be defined in their respective engineering documents.

# 4. Field Control Architecture

The field layer consists of the physical instruments and equipment installed throughout the simulated oilfield.

## 4.1 Wellsite Architecture

Three remote wellsites will be represented:

- Wellsite 01
- Wellsite 02
- Wellsite 03

Each wellsite will have its own field instrumentation and RTU.

### Wellsite Instrumentation

The proposed instrumentation includes:

| Instrument Tag | Instrument | Measurement |
|---|---|---|
| PT-001 | Pressure Transmitter | Wellhead pressure |
| TT-001 | Temperature Transmitter | Wellhead temperature |
| FT-001 | Flow Transmitter | Production flow |
| ZT-001 | Position Transmitter | Valve position feedback |

These are initial illustrative tags. The complete instrument index and tagging convention will be developed separately.

### RTU Responsibilities

Each wellsite RTU will:

- Acquire field measurements.
- Monitor digital equipment statuses.
- Process configured local control functions.
- Communicate operational data to the supervisory system.
- Report communication and device status.
- Execute only the control functions assigned to it.

The RTU will act as the interface between the wellsite instrumentation and the central supervisory environment.

## 4.2 Wellsite RTU Distribution

| Facility | Controller | Responsibility |
|---|---|---|
| Wellsite 01 | RTU-001 | Wellsite 01 monitoring and assigned control |
| Wellsite 02 | RTU-002 | Wellsite 02 monitoring and assigned control |
| Wellsite 03 | RTU-003 | Wellsite 03 monitoring and assigned control |

Each RTU will be represented as an independent simulated controller.

# 5. CPF Control Architecture

The Central Processing Facility receives production from the three wellsites through the gathering and manifold systems.

The CPF includes the simulated processing equipment and associated instrumentation.

The initial design will use a PLC-based process control implementation for the educational simulation.

## 5.1 CPF PLC

**Controller:** PLC-CPF-001

Primary responsibilities:

- Acquire CPF field instrumentation.
- Monitor separator operating conditions.
- Process configured control logic.
- Monitor equipment statuses.
- Control simulated process actuators.
- Exchange operational information with SCADA.

## 5.2 Three-Phase Separator Monitoring

The separator will be represented using three principal process measurements:

| Tag | Measurement | Purpose |
|---|---|---|
| PT-CPF-001 | Pressure | Separator pressure monitoring |
| TT-CPF-001 | Temperature | Separator temperature monitoring |
| LT-CPF-001 | Level | Liquid level monitoring |

The simulation will represent the oil, gas and produced-water separation process.

The control logic will be developed in a later implementation phase.

# 6. Distributed Control System (DCS) Considerations

Industrial oil and gas facilities commonly use Distributed Control Systems (DCS), PLCs and other process automation systems.

For Oilfield 001, we will initially implement the CPF process control using a PLC-based simulation.

A DCS architecture will be studied as an industrial reference and possible future extension.

### PLC vs DCS

| Feature | PLC | DCS |
|---|---|---|
| Typical application | Machine and process control | Large continuous processes |
| Control organization | Controller-based | Distributed control stations |
| Typical use | Equipment and process sequences | Plant-wide process control |
| Operator interface | HMI or SCADA | Integrated operator stations |

The choice of PLC for the first simulation is a project implementation decision, not a claim that every Gulf oil and gas CPF uses PLCs instead of DCS.

# 7. Emergency Shutdown System (ESD)

An Emergency Shutdown System is designed to bring equipment or a process to a defined safe state when specified hazardous conditions occur.

ESD functionality is distinct from normal process control.

The Oilfield 001 architecture will represent the functional separation between:

- Basic Process Control System (BPCS).
- Safety Instrumented System (SIS).
- Emergency Shutdown (ESD) functions.

For the educational simulation:

- Safety functions will be represented conceptually.
- Normal PLC control and simulated safety logic will remain logically separated.
- Safety-related events will be recorded.
- Safety functions will not be represented as certified or safety-rated.

**Important:** This simulation is not suitable for controlling real industrial equipment or implementing actual safety instrumented functions.

# 8. SCADA Architecture

Supervisory Control and Data Acquisition (SCADA) provides centralized monitoring and supervisory control of the simulated facility.

SCADA will collect operational data from the RTUs and CPF PLC.

### Main SCADA Functions

1. Data acquisition.
2. Process visualization.
3. Equipment status monitoring.
4. Alarm presentation.
5. Historical trend visualization.
6. Operator supervisory commands.
7. Communication status monitoring.

## 8.1 SCADA Server

The SCADA server will act as the central supervisory data-processing component.

It will:

- Receive data from industrial controllers.
- Maintain process values.
- Provide information to HMI clients.
- Manage configured alarms.
- Exchange information with the historian.

## 8.2 Human Machine Interface (HMI)

The HMI will provide the operator with a visual representation of the industrial process.

Proposed screens:

- Overall Oilfield Overview.
- Wellsite 01 Overview.
- Wellsite 02 Overview.
- Wellsite 03 Overview.
- Gathering System.
- Production Manifold.
- CPF Overview.
- Three-Phase Separator.
- Alarm Summary.
- Communication Status.

The HMI will represent process conditions and equipment states using appropriate industrial graphics.

# 9. Historian Architecture

The historian will store selected operational data for later analysis.

Proposed historical data:

- Wellhead pressure.
- Wellhead temperature.
- Production flow rates.
- Separator pressure.
- Separator temperature.
- Separator liquid levels.
- Valve positions.
- Equipment operating states.
- Alarm events.
- Controller communication status.

The historian will support:

- Historical trends.
- Process performance analysis.
- Event investigation.
- Operational reporting.

# 10. Industrial Communication Architecture

The control architecture requires communication between remote wellsites, CPF controllers and the supervisory environment.

The following technologies will be studied and considered for implementation:

| Technology | Intended learning application |
|---|---|
| Modbus TCP | Industrial controller communication |
| Modbus RTU | Serial industrial communication concepts |
| OPC UA | Structured industrial data exchange |
| Ethernet | Industrial network connectivity |
| TCP/IP | Network communication fundamentals |

The initial implementation will use a limited and clearly defined protocol set.

Protocol selection and addressing will be documented in the communications and networking architecture documents.

# 11. Engineering and Operator Workstations

The simulated facility will include separate workstation roles.

## 11.1 Operator Workstation

Purpose:

- Monitor process conditions.
- View HMI graphics.
- Acknowledge alarms.
- Issue permitted supervisory commands.

## 11.2 Engineering Workstation

Purpose:

- Configure simulated controllers.
- Develop and test control logic.
- Manage controller configurations.
- Perform authorized engineering activities.

## 11.3 OT Security Monitoring Workstation

Purpose:

- Observe industrial network activity.
- Monitor connected assets.
- Identify unusual communication.
- Review security alerts.
- Investigate recorded events.

These are logical workstation roles. Their actual machines, operating systems and network locations will be defined during implementation.

# 12. Industrial Network Interface

The control system will communicate through a dedicated industrial network architecture.

The network design will be documented separately in:

`docs/architecture/network-architecture.md`

The design will address:

- Controller connectivity.
- Wellsite communication links.
- CPF network connectivity.
- SCADA connectivity.
- Engineering workstation access.
- Historian connectivity.
- OT security monitoring access.
- Network segmentation.
- Firewall boundaries.
- Communication failure handling.

No direct assumption of unrestricted connectivity between enterprise IT and OT networks will be made.

# 13. OT Cybersecurity Integration

OT cybersecurity monitoring will be integrated into the Oilfield 001 architecture.

The security monitoring environment will observe the simulated industrial system without becoming an uncontrolled part of its process-control logic.

Proposed capabilities:

1. OT asset inventory.
2. Industrial protocol monitoring.
3. Network traffic analysis.
4. Communication anomaly detection.
5. Unauthorized access monitoring.
6. Configuration change logging.
7. Security event recording.
8. Incident investigation.

The security architecture will be documented separately in:

`docs/architecture/cybersecurity-architecture.md`

# 14. Redundancy and Availability

Industrial facilities require reliable control and communication systems.

Oilfield 001 will study the following availability concepts:

- Redundant controllers.
- Redundant communication paths.
- Redundant power supplies.
- SCADA server availability.
- Historian availability.
- Communication-loss detection.
- Recovery after component failure.

Redundancy will be introduced progressively into the simulation.

The initial implementation will not claim industrial-grade availability or certified redundancy.

# 15. Control System Operating Scenarios

The simulated architecture will eventually support the following scenarios:

| Scenario | Expected system behaviour |
|---|---|
| Normal production | Controllers monitor and regulate configured process variables |
| High wellhead pressure | Generate an alarm according to configured limits |
| Low production flow | Detect and report abnormal flow conditions |
| High separator level | Generate a process alarm |
| RTU communication loss | Identify unavailable wellsite data |
| PLC communication loss | Report CPF controller communication failure |
| Instrument failure | Identify invalid or unavailable measurement |
| Unauthorized communication | Generate an OT security alert |

These are proposed simulation scenarios. Exact alarm thresholds, trips and protective responses require separate engineering design.

# 16. Control System Data Flow

The expected operational data flow is:

1. Field instruments measure process variables.
2. Signals are acquired by the corresponding RTU or PLC.
3. Controllers process measurements and configured control logic.
4. Operational information is communicated to SCADA.
5. SCADA presents process information to the operator.
6. Selected operational values are recorded in the historian.
7. OT monitoring observes relevant network and system activity.

Supervisory commands follow an authorized path from the operator interface through the control system to the relevant controller and field equipment.

# 17. Gulf Industrial Project References

These are reference projects only. Their published architectures are not assumed to be identical to Oilfield 001.


## 17.1 CONTROL ROOM CCR-BUILDING SAMPLE 

![Saudi Aramco Operations Coordination Center](https://www.arabnews.jp/en/wp-content/uploads/sites/2/2019/11/Dahran-1024x683.jpg)

Reference:

https://www.arabnews.jp/en/opinion/article_3305/


# 18. Engineering Design Assumptions

The following assumptions define the initial Oilfield 001 architecture:

1. The facility is an educational onshore oil and gas production simulation.
2. Three independent wellsites are included.
3. Each wellsite has a simulated RTU.
4. CPF process control is initially represented using a PLC.
5. SCADA provides centralized supervisory monitoring.
6. A historian stores selected operational information.
7. OT security monitoring observes the simulated industrial environment.
8. Safety functions are educational representations only.
9. Communication protocols will be selected during implementation.
10. The architecture will evolve as the project develops.

All assumptions are subject to engineering review.

# 19. Future Development

The following work remains:

- Detailed RTU architecture.
- Detailed CPF PLC architecture.
- Controller I/O architecture.
- Control loop documentation.
- Instrument index.
- Communication architecture.
- Network topology.
- SCADA implementation.
- HMI screen development.
- Historian implementation.
- OT cybersecurity integration.
- System testing and validation.



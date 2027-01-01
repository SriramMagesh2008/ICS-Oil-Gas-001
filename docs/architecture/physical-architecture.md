
# Oilfield 001 — Physical Architecture
## Complete Onshore Oil & Gas Production Field

**Project:** Oilfield 001 — Complete Onshore Oil & Gas Field ICS  
**Document:** Physical Architecture  
**Version:** 1.0  

---

## 1. Introduction

This document defines the physical process architecture of Oilfield 001, a simulated onshore oil and gas production field.

The architecture represents the physical journey of produced fluids from underground reservoirs to a central processing facility (CPF).

The simulated field consists of:

- Three onshore production wellsites.
- Wellheads and Christmas tree assemblies.
- Production choke valves.
- Production flowlines.
- A gathering pipeline network.
- A production manifold.
- A central processing facility.
- A three-phase production separator.
- Oil, gas and produced-water handling sections.
- Field instrumentation and measurement points.

The physical architecture forms the foundation for the project's control system, industrial network, SCADA and OT cybersecurity implementation.

**Important:** Oilfield 001 is an independent educational simulation. It is not an official Saudi Aramco, ADNOC or other operator facility design.

---

## 2. Overall Production Process

An onshore oil and gas production field collects fluids from multiple wells and transports them to processing facilities.

The produced fluid may contain:

- Crude oil.
- Natural gas.
- Formation water.
- Sand and other solid particles.
- Dissolved gases and other impurities.

The production facility separates the incoming wellstream into different phases for further treatment and handling.

### 2.1 Complete Production Flow

```mermaid
flowchart TD
    A[Underground Reservoirs]

    A --> B1[Wellsite 01]
    A --> B2[Wellsite 02]
    A --> B3[Wellsite 03]

    B1 --> C1[Wellhead and Christmas Tree]
    B2 --> C2[Wellhead and Christmas Tree]
    B3 --> C3[Wellhead and Christmas Tree]

    C1 --> D1[Production Choke]
    C2 --> D2[Production Choke]
    C3 --> D3[Production Choke]

    D1 --> E[Production Flowlines]
    D2 --> E
    D3 --> E

    E --> F[Gathering System]
    F --> G[Production Manifold]

    G --> H[Central Processing Facility]
    H --> I[Three-Phase Separator]

    I --> J[Oil Handling]
    I --> K[Gas Handling]
    I --> L[Produced Water Handling]
```

The process is based on a typical production-facility arrangement in which wellheads feed gathering and manifold systems before entering a processing facility. [Reference: ABB Oil and Gas Production Handbook](https://new.abb.com/oil-and-gas/production-book/facilities-processes).

---

## 3. Production Wellsites

Oilfield 001 contains three independent production wellsites.

| Wellsite | Equipment ID | Description |
|---|---|---|
| Wellsite 01 | WS-001 | Production Well 01 |
| Wellsite 02 | WS-002 | Production Well 02 |
| Wellsite 03 | WS-003 | Production Well 03 |

Each wellsite represents an individual producing well connected to the central gathering network.

### 3.1 Wellsite Physical Equipment

Each simulated wellsite contains:

1. Underground reservoir connection.
2. Well casing and tubing (conceptual representation).
3. Wellhead assembly.
4. Christmas tree.
5. Master isolation valves.
6. Production wing valve.
7. Production choke.
8. Pressure measurement.
9. Temperature measurement.
10. Flow measurement.
11. Production flowline.
12. Local instrumentation and control interface.

### 3.2 Wellhead

The wellhead is the pressure-containing equipment installed at the surface of the well.

Its functions include:

- Supporting casing and tubing.
- Maintaining pressure containment.
- Providing the mechanical interface for the Christmas tree.
- Supporting well access and production equipment.

The wellhead is not simply a pipe connection. It is a critical part of the well's mechanical pressure boundary.

### 3.3 Christmas Tree

The Christmas tree is the assembly of valves, connections and associated equipment installed above the wellhead.

Its functions include:

- Controlling production flow.
- Isolating the well.
- Providing access for selected well operations.
- Connecting the well to the production flowline.

Typical components include:

- Upper master valve.
- Lower master valve.
- Production wing valve.
- Swab valve.
- Choke connection.
- Pressure monitoring connections.

The exact arrangement varies between well designs. Oilfield 001 uses a simplified conceptual arrangement.

### 3.4 Production Choke

The production choke restricts the flow of produced fluid from the well.

Its purpose is to regulate production rate and control the pressure reduction between the well and downstream production equipment.

In Oilfield 001, the choke is represented as a controllable process element.

The simulation will represent:

- Choke opening percentage.
- Upstream pressure.
- Downstream pressure.
- Estimated production flow.
- Choke operating status.

A change in choke position will influence simulated production flow and downstream process conditions.

---

## 4. Field Instrumentation

Instrumentation measures the physical conditions of the production process.

The simulation will use representative pressure, temperature, flow and valve-position measurements.

| Instrument | Tag Example | Measurement |
|---|---|---|
| Pressure Transmitter | PT-001 | Wellhead pressure |
| Temperature Transmitter | TT-001 | Wellstream temperature |
| Flow Transmitter | FT-001 | Production flow |
| Position Transmitter | ZT-001 | Choke position |

Each wellsite will have its own set of instrument tags.

### 4.1 Wellsite Tag Convention

| Wellsite | Pressure | Temperature | Flow | Choke Position |
|---|---|---|---|---|
| WS-001 | PT-001 | TT-001 | FT-001 | ZT-001 |
| WS-002 | PT-002 | TT-002 | FT-002 | ZT-002 |
| WS-003 | PT-003 | TT-003 | FT-003 | ZT-003 |

These are project-specific illustrative tags, not actual operator tag assignments.

### 4.2 Instrument Functions

**Pressure Transmitter (PT)**

Measures pressure at a selected process location.

**Temperature Transmitter (TT)**

Measures the temperature of the produced fluid.

**Flow Transmitter (FT)**

Measures or represents the production flow rate.

**Position Transmitter (ZT)**

Reports the position of a controllable valve or choke.

The simulator will generate values for these instruments. Later, these values will become inputs to the control and SCADA layers.

---

## 5. Production Flowlines

A production flowline transports produced fluid from an individual wellsite towards the gathering network.

Each wellsite has its own production flowline.

| Flowline | Source | Destination |
|---|---|---|
| FL-001 | WS-001 | Gathering System |
| FL-002 | WS-002 | Gathering System |
| FL-003 | WS-003 | Gathering System |

The flowlines carry a multiphase wellstream in the simulation.

The simulated wellstream may contain oil, gas and water.

The flowline model will represent:

- Flow rate.
- Pressure.
- Temperature.
- Flow availability.
- Abnormal operating conditions.

Actual pipeline design requires engineering calculations for pressure rating, materials, corrosion, thermal conditions, hydraulics and other factors. These are outside the initial simulation scope.

---

## 6. Gathering System

The gathering system collects production from multiple wellsites and transports the combined wellstream towards the production manifold.

Oilfield 001 uses a simplified three-branch gathering arrangement.

### 6.1 Gathering System Structure

```mermaid
flowchart TD
    A[WS-001] --> D[Gathering Network]
    B[WS-002] --> D
    C[WS-003] --> D

    D --> E[Common Gathering Header]
    E --> F[Production Manifold]
```

### 6.2 Gathering System Functions

- Collect production from individual wells.
- Transport wellstream to the processing facility.
- Support isolation of individual branches.
- Allow the simulated field to operate with one or more wells unavailable.
- Provide a common production path towards the manifold.

### 6.3 Simulation Requirements

The gathering system will eventually represent:

- Individual well flow contributions.
- Combined gathering flow.
- Branch availability.
- Pipeline pressure.
- Simulated abnormal flow conditions.

---

## 7. Production Manifold

The production manifold is a piping and valve arrangement used to collect and route production from multiple wells.

In Oilfield 001, it receives the three wellsite production streams.

### 7.1 Manifold Functions

- Collect incoming wellstreams.
- Combine production from selected wells.
- Isolate individual well connections.
- Provide routing towards the CPF.
- Represent the common production header.

### 7.2 Production Manifold Equipment

| Equipment ID | Equipment |
|---|---|
| MAN-001 | Production Manifold |
| XV-001 | Wellsite 01 Isolation Valve |
| XV-002 | Wellsite 02 Isolation Valve |
| XV-003 | Wellsite 03 Isolation Valve |
| PT-010 | Manifold Pressure Transmitter |
| FT-010 | Combined Production Flow Measurement |

The equipment and tags are illustrative project definitions.

### 7.3 Manifold Flow

```mermaid
flowchart LR
    A[WS-001] --> D[XV-001]
    B[WS-002] --> E[XV-002]
    C[WS-003] --> F[XV-003]

    D --> G[Production Manifold]
    E --> G
    F --> G

    G --> H[CPF Inlet]
```

---

## 8. Central Processing Facility (CPF)

The Central Processing Facility receives produced fluids from the field and performs initial processing.

In Oilfield 001, the CPF contains a simplified production separation process.

### 8.1 CPF Main Equipment

| Equipment ID | Equipment | Purpose |
|---|---|---|
| CPF-001 | Central Processing Facility | Main production facility |
| SEP-001 | Three-Phase Separator | Separates gas, oil and water |
| PT-101 | Separator Pressure Transmitter | Measures vessel pressure |
| TT-101 | Separator Temperature Transmitter | Measures process temperature |
| LT-101 | Separator Level Transmitter | Measures liquid level |
| FT-101 | Oil Outlet Flow Measurement | Represents oil flow |
| FT-102 | Gas Outlet Flow Measurement | Represents gas flow |
| FT-103 | Water Outlet Flow Measurement | Represents water flow |

### 8.2 CPF Process

The combined wellstream enters the CPF through the production inlet.

The stream then enters the simulated three-phase separator.

The separator divides the incoming fluid into:

1. Gas phase.
2. Oil phase.
3. Water phase.

Each separated phase is directed towards its corresponding handling section.

---

## 9. Three-Phase Separator

The three-phase separator is a pressure vessel used to separate gas, oil and water from the incoming production stream.

Oilfield 001 uses a conceptual horizontal three-phase separator.

<figure>
<!-- Conceptual illustration to be created as part of the project -->
</figure>

### 9.1 Separator Working Principle

The incoming production fluid enters the vessel.

Separation occurs primarily because the different phases have different densities and physical properties.

In a simplified gravity separator:

- Gas separates from the liquid and occupies the upper region.
- Oil forms a liquid layer.
- Water settles towards the lower region.

Internal equipment such as inlet devices, weirs and mist extractors may be used in real separators. Their design depends on the process and vessel configuration.

### 9.2 Separator Instrumentation

| Tag | Instrument | Purpose |
|---|---|---|
| PT-101 | Pressure Transmitter | Monitors vessel pressure |
| TT-101 | Temperature Transmitter | Monitors vessel temperature |
| LT-101 | Level Transmitter | Monitors liquid level |
| LT-102 | Interface Level Measurement | Represents oil-water interface |

### 9.3 Separator Simulation Variables

The simulation will represent:

- Inlet flow.
- Vessel pressure.
- Vessel temperature.
- Total liquid level.
- Oil-water interface level.
- Gas outlet flow.
- Oil outlet flow.
- Water outlet flow.

The initial simulator will use simplified mass-balance and separation assumptions. It will not claim to reproduce the detailed thermodynamics or hydraulic performance of an industrial separator.

---

## 10. Oil, Gas and Water Handling

After separation, each phase follows a different process path.

### 10.1 Oil Handling

The separated oil leaves the separator through the oil outlet.

The educational model will represent:

- Oil outlet flow.
- Oil outlet valve status.
- Oil production total.

Further treatment, stabilization, storage and export are outside the initial process simulation.

### 10.2 Gas Handling

The separated gas leaves through the gas outlet.

The educational model will represent:

- Gas outlet flow.
- Gas outlet pressure.
- Gas outlet valve status.

Gas compression, dehydration, sweetening and export are future extensions, not implemented process claims.

### 10.3 Produced Water Handling

The separated produced water leaves through the water outlet.

The educational model will represent:

- Water outlet flow.
- Water outlet valve status.
- Produced-water total.

Water treatment, reinjection and disposal systems are outside the initial process simulation.

---

## 11. Physical Equipment Summary

| Area | Main Equipment |
|---|---|
| Wellsite 01 | Wellhead, Christmas Tree, Choke, Instruments |
| Wellsite 02 | Wellhead, Christmas Tree, Choke, Instruments |
| Wellsite 03 | Wellhead, Christmas Tree, Choke, Instruments |
| Flowlines | Three Production Flowlines |
| Gathering | Gathering Network and Common Header |
| Manifold | Production Manifold and Isolation Valves |
| CPF | Production Inlet and Process Equipment |
| Separation | Three-Phase Separator |
| Oil Handling | Oil Outlet |
| Gas Handling | Gas Outlet |
| Water Handling | Produced-Water Outlet |

---

## 12. Complete Physical Process Diagram

```mermaid
flowchart TD
    subgraph FIELD["ONSHORE PRODUCTION FIELD"]
        subgraph W1["WELLSITE 01"]
            R1[Reservoir 01]
            WH1[Wellhead 01]
            CT1[Christmas Tree 01]
            CH1[Production Choke 01]
            R1 --> WH1 --> CT1 --> CH1
        end

        subgraph W2["WELLSITE 02"]
            R2[Reservoir 02]
            WH2[Wellhead 02]
            CT2[Christmas Tree 02]
            CH2[Production Choke 02]
            R2 --> WH2 --> CT2 --> CH2
        end

        subgraph W3["WELLSITE 03"]
            R3[Reservoir 03]
            WH3[Wellhead 03]
            CT3[Christmas Tree 03]
            CH3[Production Choke 03]
            R3 --> WH3 --> CT3 --> CH3
        end
    end

    CH1 --> FL1[Flowline 01]
    CH2 --> FL2[Flowline 02]
    CH3 --> FL3[Flowline 03]

    FL1 --> GS[Gathering System]
    FL2 --> GS
    FL3 --> GS

    GS --> PM[Production Manifold]
    PM --> IN[CPF Production Inlet]
    IN --> SEP[Three-Phase Separator]

    SEP --> OIL[Oil Handling]
    SEP --> GAS[Gas Handling]
    SEP --> WATER[Produced Water Handling]
```

---

## 13. Engineering Assumptions

The following assumptions define the initial physical simulation.

1. The field contains three producing wellsites.
2. All three wells produce a simulated multiphase wellstream.
3. Each wellsite has a simplified wellhead and Christmas tree arrangement.
4. Each wellsite has a controllable production choke.
5. Each wellsite has an individual production flowline.
6. All three flowlines connect to a common gathering network.
7. The gathering network feeds one production manifold.
8. The production manifold feeds one CPF.
9. The CPF contains one conceptual three-phase separator.
10. The separator produces simulated gas, oil and water streams.
11. Process values are generated by software.
12. Equipment behavior is simplified for educational purposes.

These assumptions are project design decisions, not claims about a specific operating oilfield.

---

## 14. Simulation Limitations

Oilfield 001 is not a real oilfield engineering design.

The initial simulation will not implement:

- Real reservoir engineering.
- Detailed multiphase flow hydraulics.
- Real pipeline stress calculations.
- Pressure-vessel mechanical design.
- Detailed thermodynamic separation models.
- Real equipment sizing.
- Certified safety instrumented functions.
- Actual emergency shutdown engineering.
- Real-world production optimization.

No simulated output should be used to operate real equipment or make real production decisions.

---

## 15. Relationship With Other Project Architectures

The physical architecture defines the process equipment.

The other architecture documents define how this equipment is monitored, controlled and protected.

| Architecture | Responsibility |
|---|---|
| Physical Architecture | Wells, pipelines, manifold and CPF |
| Control Architecture | RTUs, PLCs and process control |
| Network Architecture | Industrial communication and network topology |
| Cybersecurity Architecture | Monitoring, detection and access security |

The physical process will become the foundation for the software implementation.

---

## 16. Future Implementation

The physical model will eventually be represented in software.

Planned implementation stages:

1. Create three simulated wellsites.
2. Generate pressure, temperature and flow values.
3. Implement choke position and flow behavior.
4. Build the gathering and manifold model.
5. Implement the CPF process.
6. Simulate three-phase separation.
7. Connect process values to simulated control equipment.
8. Display process conditions through an HMI.
9. Add OT network monitoring and cybersecurity detection.

The project will progress from a physical process model into a working simulated industrial control environment.

---

## 17. Technical References

The following public references provide general engineering context. They are not proprietary operator drawings.

1. ABB — Oil and Gas Production Handbook, Facilities and Processes  
   https://new.abb.com/oil-and-gas/production-book/facilities-processes

2. AAPG — Surface Production Equipment  
   https://wiki.aapg.org/Surface_production_equipment

3. ABB — Oil and Gas Production Handbook, Manifolds and Gathering  
   https://library.e.abb.com/public/34d5b70e18f7d6c8c1257be500438ac3/Oil%20and%20gas%20production%20handbook%20ed3x0_web.pdf

---

**End of Document**

**Oilfield 001 — Complete Onshore Oil & Gas Field ICS**  
*An independent educational OT and industrial cybersecurity simulation.*

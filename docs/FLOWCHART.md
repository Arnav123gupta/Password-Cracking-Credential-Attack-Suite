# PCCAS — System Architecture and Workflow

This document describes the local, simulation-only architecture of PCCAS.

## 1. System architecture

```mermaid
flowchart TB
    U["Student / Operator"] --> M["main.py<br/>Application entry point"]
    D["Local synthetic fixtures<br/>data/*.json"] --> M

    M --> G["Synthetic test-data generator"]
    M --> P["Password analyzer"]
    M --> C["Password policy checker"]
    M --> H["Hash-format analyzer"]
    M --> S["Resistance / lockout simulator"]
    M --> L["Mock credential lab"]

    G --> R["Report generator"]
    P --> R
    C --> R
    H --> R
    S --> R
    L --> R

    R --> J["reports/pccas_report.json"]
    R --> T["reports/pccas_report.txt"]

    Q["Automated tests<br/>tests/"] -. "verify modules" .-> M

    classDef input fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef core fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    classDef output fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef guard fill:#fef3c7,stroke:#d97706,color:#78350f
    class U,D input
    class M,G,P,C,H,S,L core
    class R,J,T output
    class Q guard
```

## 2. Execution workflow

```mermaid
flowchart TD
    A([Start]) --> B["Run main.py"]
    B --> C["Load / generate synthetic test data"]
    C --> D["Analyze built-in sample password"]
    D --> E["Evaluate local password policy"]
    E --> F["Inspect synthetic hash-like sample"]
    F --> G["Calculate theoretical search-space estimate"]
    G --> H["Run local resistance / lockout demonstration"]
    H --> I["Display Linux Shadow and Windows SAM placeholders"]
    I --> J["Assess mock risk labels and MFA flags"]
    J --> K["Generate JSON and TXT reports"]
    K --> L["Print completion summary"]
    L --> M([End])
```

## 3. Module responsibility map

| Component | Responsibility | Output |
|---|---|---|
| `main.py` | Coordinates the local demo | Combined result |
| `dictionary_generator.py` | Creates synthetic labeled samples | Dataset metadata |
| `password_analyzer.py` | Estimates sample characteristics | Rating and suggestions |
| `policy_checker.py` | Checks configured local rules | Pass/fail and findings |
| `hash_format_analyzer.py` | Inspects sample structure | Heuristic format hint |
| `attack_simulator.py` | Demonstrates resistance concepts mathematically and locally | Simulation / estimate |
| `credential_lab.py` | Shows platform placeholders and evaluates mock labels | Illustrative risk indicators |
| `report_generator.py` | Writes the demonstration results | JSON and TXT files |

## 4. Safety and trust boundaries

- Inputs are fixed synthetic examples or mock labels.
- The platform-format examples are placeholders, not extracted system records.
- No `/etc/shadow`, Windows SAM/SYSTEM hive, password dump, or real credential store is read.
- No password guesses are generated or tried against accounts.
- No login endpoint, external authentication service, or third-party account is contacted.
- The resistance estimate is arithmetic only; it is not a cracking operation.
- Generated reports must be checked to ensure that no real secrets have been added.

## 5. Diagram notes

The arrows show the intended local demonstration flow. The tests are a verification layer, not a runtime dependency of the application. The report generator receives the module results and writes local files under `reports/`.

# IIoT Data Analytics & Reconciliation Suite

**Deloitte Australia Technology Job Simulation | Enterprise Solution for Daikibo Industrials**

## 📋 Executive Summary

Modern manufacturing environments often suffer from "Data Silos" where disparate IIoT sensors generate telemetry in conflicting formats. This project provides a robust Python-driven Reconciliation Engine designed for Daikibo Industrials to bridge the gap between raw edge-device data and high-level business intelligence.

This repository encompasses both the technical implementation (data processing) and the strategic planning (development proposal) required for a full-scale industrial dashboard.

### 📂 Root Directory

- **main.py** - The core engine containing logic for telemetry reconciliation and data standardization.
- **Daikibo_Dashboard_Development_Proposal.pdf** - Strategic technical proposal outlining the SDLC, resource estimation, and system architecture.
- **data-1.json** - Raw telemetry input representing sensor stream 1.
- **data-2.json** - Raw telemetry input representing sensor stream 2.
- **data-result.json** - The finalized, reconciled enterprise-ready data output.
- **README.md** - Professional project documentation.

## 🛠 Technical Implementation Details

### 1. Data Reconciliation Logic

The engine processes fragmented IIoT strings and maps them to a unified schema. This ensures that downstream analytics tools (like real-time dashboards) receive clean, validated, and high-integrity data without latency.

Key Features:
- Unified schema mapping across heterogeneous device types
- Real-time telemetry standardization
- Data validation and integrity checks
- Automatic conflict resolution and deduplication

### 2. Strategic Planning (The Proposal)

The included Development Proposal covers the following critical areas:

- **Project Scope** - Defining the boundaries of the Dashboard MVP.
- **Intranet & Web Security** - Implementation of secure authentication and internal hosting protocols.
- **Resource Estimation** - Calculated man-hour requirements for front-end, back-end, and QA phases.
- **System Architecture** - Microservices design for scalability and maintainability.

## 🚀 Installation & Execution

### Prerequisites

- Python 3.10+
- Standard Library (No external dependencies required for core reconciliation)

### Running the Engine

Execute the main script to process the raw JSON files into a reconciled output:

```bash
python3 main.py
```

### Validating Results

Compare the `data-result.json` with the input files to verify the standardization accuracy:

```bash
# Verify the output structure
python3 -m json.tool data-result.json
```

## 🧪 Quality Assurance & Methodology

**Data Integrity:** Validated through iterative parsing of industrial telemetry formats.

**Error Handling:** Implemented to manage missing keys or malformed JSON objects from edge devices.

**Formal Communication:** Technical documentation follows enterprise standards for client-facing artifacts.

---

*For detailed technical specifications and development roadmap, refer to the Development Proposal document.*

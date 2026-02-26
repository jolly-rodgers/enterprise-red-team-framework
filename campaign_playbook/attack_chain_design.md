# Attack Chain Design
## End-to-End Adversarial Simulation Model

---

## 1. Overview

This document outlines a structured attack chain representing a realistic financially motivated adversary operating within a hybrid enterprise financial environment.

The objective is to simulate identity abuse, privilege escalation, and lateral movement patterns commonly observed in targeted intrusions against financial institutions.

This model emphasizes measurable detection validation and control testing rather than disruptive exploitation.

---

## 2. Phase 1 – Initial Foothold (Assumed Access)

The simulation begins with an assumed low-privilege foothold:

- Standard domain user credential
- Authenticated VPN access
- Compromised service account
- Authenticated web application access

Primary validation focus:

- Conditional access enforcement
- Multi-factor authentication enforcement
- VPN anomaly detection
- Identity telemetry logging completeness

---

## 3. Phase 2 – Internal Reconnaissance

Objective: Map privilege boundaries and identify escalation paths.

Activities (conceptual only):

- Active Directory enumeration
- Group membership mapping
- Service account discovery
- Kerberos Service Principal Name (SPN) enumeration
- Delegation configuration review
- Trust relationship mapping
- Identification of Tier 0 adjacency

Detection Hypotheses Tested:

- Abnormal LDAP query volume
- Suspicious SPN request activity
- Enumeration from non-admin user context
- Identity analytics flagging unusual reconnaissance behavior

---

## 4. Phase 3 – Privilege Escalation Paths

Potential escalation vectors evaluated:

### 4.1 Kerberoasting Exposure
- Identification of service accounts with weak encryption or high-privilege delegation
- Validation of ticket request monitoring controls
- Detection of abnormal 4769 event frequency

### 4.2 Delegation Abuse
- Unconstrained delegation exposure
- Constrained delegation misconfiguration
- Resource-based constrained delegation weaknesses

### 4.3 Privileged Group Misconfiguration
- Nested group exposure
- Stale administrative accounts
- Service accounts placed in Tier 0 groups

### 4.4 Token & Session Abuse (Conceptual)
- Review of privileged logon session exposure
- Access token impersonation risk evaluation
- Session isolation validation

No destructive persistence or unauthorized modification is performed.

---

## 5. Phase 4 – Lateral Movement Modeling

Objective: Evaluate reachability and segmentation controls.

Movement Techniques Assessed (Conceptual):

- SMB-based remote execution
- WinRM remote management
- WMI-based execution
- RDP access controls
- Service creation pathways

Validation Focus:

- EDR behavioral detection
- Network segmentation enforcement
- Privileged access workstation policy enforcement
- Lateral movement logging fidelity
- East-west traffic monitoring effectiveness

Metrics Captured:

- Time-to-Detect (TTD)
- Alert severity classification
- SOC escalation workflow timing
- False negative indicators

---

## 6. Phase 5 – High-Value Asset Access Simulation

Objective: Assess access pathways to Tier 0 and sensitive financial systems.

Assets evaluated:

- Domain Controllers
- Identity Federation infrastructure
- Privileged Access Management systems
- Sensitive financial data repositories

Simulation Approach:

- Dry-run path validation
- Privilege chain confirmation
- Detection signal validation
- No modification of production data

---

## 7. Phase 6 – Data Staging & Exfiltration Simulation

No real data exfiltration is performed.

Instead, the simulation tests:

- Data access logging controls
- DLP alerting mechanisms
- Outbound traffic anomaly detection
- Cloud storage misuse detection

Exfiltration modeling focuses on detection quality rather than data transfer.

---

## 8. Detection & Response Measurement

For each phase:

- Defined detection hypothesis
- Expected telemetry source
- Expected SOC response workflow
- Measured TTD and TTC
- Gap identification

This transforms the exercise from a penetration test into a measurable resilience assessment.

---

## 9. Cleanup & Governance

At campaign conclusion:

- Remove test artifacts
- Validate no persistence remains
- Document all actions performed
- Deliver executive and technical reporting
- Provide prioritized remediation guidance

All actions mapped to relevant NIST CSF control families and financial regulatory guidance for audit traceability.

---

## 10. Strategic Outcome

The campaign provides:

- Identity boundary risk quantification
- Privilege concentration mapping
- Detection capability assessment
- Lateral movement exposure visibility
- Actionable hardening roadmap

The goal is sustainable defensive improvement, not technical spectacle.


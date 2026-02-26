# Threat Model
## Adversarial Simulation – Regulated Financial Institution

---

## 1. Campaign Objective

Simulate a financially motivated threat actor targeting a hybrid enterprise financial environment in order to:

- Evaluate identity boundary enforcement within Active Directory and cloud identity systems
- Assess privilege escalation exposure and Tier 0 asset protection
- Measure detection effectiveness and response latency across lateral movement scenarios
- Validate control resilience against credential abuse and persistence techniques
- Provide actionable remediation guidance aligned to regulatory expectations

This simulation emphasizes measurable defensive improvement rather than disruption.

---

## 2. Assumed Threat Actor Profile

Modeled after financially motivated intrusion groups targeting financial institutions.

Characteristics:

- Initial access via credential compromise or web application weakness
- Heavy reliance on identity abuse rather than zero-day exploitation
- Lateral movement across Windows enterprise environments
- Targeting privileged access and sensitive financial data repositories
- Operational security discipline to evade commodity detection tooling

Primary ATT&CK Tactic Focus:

- Initial Access
- Credential Access
- Privilege Escalation
- Lateral Movement
- Defense Evasion
- Collection
- Exfiltration (simulated only)

---

## 3. Assumed Environment

Hybrid enterprise architecture typical of a global bank:

- On-prem Active Directory (multi-tiered)
- Windows Server and Windows client estate
- Hybrid Azure AD / cloud identity integration
- Endpoint Detection & Response (EDR)
- Centralized SIEM logging
- Privileged Access Management (PAM) controls
- Segmented production, development, and user networks

---

## 4. Trust Boundaries & Critical Assets

High-Value Assets (HVA):

- Domain Controllers (Tier 0)
- Identity Federation Services
- Privileged Access Management systems
- Financial transaction platforms
- Sensitive customer data repositories
- Security logging infrastructure

Primary Trust Boundaries:

- User tier → Server tier
- Server tier → Domain Controllers
- On-prem identity → Cloud identity
- Corporate network → Production network

---

## 5. Initial Access Scenarios (Conceptual)

The campaign assumes one of the following non-destructive footholds:

1. Compromised standard user credentials
2. Authenticated web application access with role misconfiguration
3. Valid VPN access using harvested credentials
4. Compromised low-privilege service account

No destructive payload delivery or exploit weaponization is performed.

---

## 6. Success Criteria

Technical Success Criteria:

- Identification of shortest path to Tier 0 assets
- Demonstration of privilege escalation feasibility
- Mapping of lateral movement reachability
- Validation of detection gaps or alerting latency
- Measurement of Time-to-Detect (TTD) and Time-to-Contain (TTC)

Operational Success Criteria:

- No production impact
- Full logging and traceability of actions
- Adherence to change control windows
- Executive-ready reporting within agreed timelines

---

## 7. Safety & Governance Controls

To ensure alignment with financial regulatory standards:

- All testing conducted within approved scope
- Use of dedicated test accounts where possible
- No persistence left in environment post-exercise
- No modification of production financial data
- All artifacts removed or documented at conclusion
- Activities mapped to NIST CSF and FFIEC guidance for audit traceability

---

## 8. Risk Measurement Philosophy

This simulation prioritizes:

- Identity abuse exposure
- Privilege concentration
- Detection blind spots
- Response coordination gaps
- Control misconfigurations

The goal is not to demonstrate technical novelty, but to quantify defensive maturity and reduce real-world risk exposure.


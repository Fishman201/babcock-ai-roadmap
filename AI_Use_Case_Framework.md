# Babcock Global AI Use Case Submission Framework

> [!NOTE]
> This framework is used to capture essential details about proposed AI use cases across Babcock. It ensures proper identification, governance, risk classification, and alignment with the Global AI Use Policy and AI Use Manual.

---

## Section 1: Identification
- **Sector:** (Nuclear, Marine, Land, Mission Systems, Aviation)
- **Business Unit:** [Text Entry]
- **Function:** (e.g., Engineering, Commercial, IT, HR, etc.)

---

## Section 2: Basic Information & 'Why AI?' Assessment
The 'Why AI?' assessment ensures the business objective is clearly understood and confirms AI is justified against foreseeable risks.

- **4. AI Use Case Title:** (A clear, short title describing what the AI will do)
- **5. Primary Contact (Initiator):** Name, Title, Email
- **6. Brief description of the Use Case:** High-level summary of the problem, the AI solution, and the intended outcome.
- **7. Intended Deployment Context:** Internal, customer-facing, product-related, shared.
- **8. Intended Users and Outputs:** Who will use the AI and what outputs it will produce.
- **9. AI Category:**
    - Descriptive / Diagnostic AI (Pattern discovery, classification, anomaly detection, dashboards)
    - Generative AI (Text, code, images, designs, synthetic data generation)
    - Predictive AI (Statistical / ML Models, Forecasting, risk scoring, failure prediction)
    - Natural Language Processing (Entity extraction, translation, sentiment analysis, search)
    - Computer vision (Image/video recognition, object detection, inspection)
    - Autonomous / Agentic Systems (Systems that plan, decide, and act with limited supervision)
- **10. Non-AI Alternatives Considered:** Describe any non-AI options that have been considered.
- **11. Justification for Using AI:** Explain why AI is needed and how it provides additional value over non-AI approaches.
- **12. Urgency:** Categorize as Normal, High, or Critical.

---

## Section 3: Governance & Mandatory Roles
Tier 2+ use cases must assign named role holders accountable throughout the AI lifecycle.

- **13. Business Owner:** Accountable for business purpose and benefits.
- **14. Technical Owner:** Accountable for design and lifecycle control.
- **15. Risk Owner:** Accountable for risk classification and acceptance.
- **16. Data Owner:** Authorising dataset use.
- **17. Funding:** Status (Secured, Budgeted, Unsecured).

---

## Section 4: Data Sources, Privacy & Security
- **18. Data Requirements:** Describe the data needed and its source.
- **19. Data Cleansing Required?** Explain any preparation required.
- **20. Personal or Sensitive Data Involved?** Yes / No
- **21. DPIA completed or requested?** Yes / No
- **22. Export Controls Gate:** Defence, dual-use, or sanctioned data involved? Yes / No

---

## Section 5: Autonomy & Agentic Assessment
- **23. Level of Autonomy:** Recommendation Only, Human-in-the-loop, Decision Support, Full Autonomy.
- **24. System Permissions:** (Read, Write, Delete, Workflow Trigger, API access).
- **25. Persistent State:** (Memory / Self-initiated behavior): Yes / No
- **26. Human-in-the-Loop:** Confirm if the system operates without continuous prompts.

---

## Section 6: Collaboration & Jurisdiction
- **27. Internal Dependencies:** Teams required to deliver.
- **28. Third-Party Involvement:** Vendors and tools (e.g., Azure OpenAI, AWS).
- **29. Jurisdiction & Hosting:** Data residency and processing locations.
- **30. Vendor Access:** Cross-border access requirements.

---

## Section 7: Compliance & Risk
- **32. Domain / Safety Criticality:** High impact operations? Yes / No
- **33. Workforce Impact:** Affecting recruitment or performance profiling? Yes / No
- **34. Foreseeable Risks:** List technical, ethical, and legal risks.
- **35. Stop Rule Check:** Any prohibited use risk (e.g., autonomous weapons)?

---

## Section 9: Committee Steering (Scoring & Prioritization)
The final prioritization score (0-100) is calculated based on the following weighted criteria:
 
| Criteria             | Weight | Description                                                   | Scoring Scale (1 = Low, 5 = High)                               |
|----------------------|:------:|---------------------------------------------------------------|-----------------------------------------------------------------|
| **Value Score**      |  30%   | The potential financial or strategic benefit of the use case. | `1`: < £100k (Marginal) -> `5`: > £1M (Very High)                |
| **Feasibility**      |  20%   | The technical and organizational ease of delivery.            | `1`: Not Feasible -> `5`: Straightforward                       |
| **Data Readiness**   |  15%   | The availability, quality, and ownership of required data.    | `1`: Data Unavailable -> `5`: Data Fully Ready & Approved       |
| **Risk Score**       |  15%   | The level of residual risk after controls are applied.        | `1`: High Risk -> `5`: Minimal Risk (Note: Inverted scale)      |
| **Time-to-Value**    |  10%   | The speed at which measurable value can be realized.          | `1`: > 18 months -> `5`: < 3 months (Note: Inverted scale)      |
| **Strategic Priority** |  10%   | Alignment with core Babcock strategic objectives.             | `1`: Low Alignment -> `5`: Core Strategic Objective             |
| **Total**            | **100%** | **Overall Prioritization Score**                              | **Calculated score out of 100**                                 |

### Value vs. Feasibility Prioritization Matrix
Used by the Committee Steering group to categorize initiatives into strategic workstreams.

| Value \ Feasibility | Low Feasibility (1-2) | Medium Feasibility (3) | High Feasibility (4-5) |
| :--- | :--- | :--- | :--- |
| **High Value (4-5)** | ⚠️ **Major Projects**<br>Plan carefully; high risk/reward | 🚀 **Strategic Bets**<br>High impact, moderate effort | ⭐ **Quick Wins**<br>Top priority; immediate ROI |
| **Medium Value (3)** | ⚖️ **Evaluate**<br>Requires strong justification | 💼 **Core Portfolio**<br>Standard continuous improvement | 🍎 **Low-Hanging Fruit**<br>Execute if capacity allows |
| **Low Value (1-2)**  | ⛔ **Time Sinks**<br>Discard or reject | ⏸️ **Distractions**<br>Deprioritize | 🩹 **Fill-ins**<br>Minor quality-of-life updates |

---

## Section 10: Roadmap & Digital Governance
> [!TIP]
> The **Babcock AI Portfolio Portal** (AIDEX) maintains a live digital record of all 47 framework points for every submission.

- **Intake Drill-down:** Steering members can "drill down" into any ranked initiative to view the full detailed intake form.
- **Formal Export:** Every intake form can be exported as a formal Markdown document for audit and compliance records.
- **Quarterly Slots:** The Top 5 initiatives per quarter are automatically prioritized for executive review.

---

## Appendix: Scoring Logic Implementation (Python)
The following code block serves as the reference implementation for the weighting engine and mapping logic used in the portal.

```python
# Weights assigned per Section 9 criteria
WEIGHTS = {
    'value': 0.30,
    'feasibility': 0.20,
    'data_readiness': 0.15,
    'risk': 0.15,
    'time_to_value': 0.10,
    'strategic_fit': 0.10
}

def calculate_prioritization_score(data):
    """Calculates a weighted score out of 100 based on 1-5 qualitative scores."""
    score = (
        data.get('value', 1) * 20 * WEIGHTS['value'] +
        data.get('feasibility', 1) * 20 * WEIGHTS['feasibility'] +
        data.get('data_readiness', 1) * 20 * WEIGHTS['data_readiness'] +
        data.get('risk_score', 1) * 20 * WEIGHTS['risk'] +
        data.get('ttv_score', 1) * 20 * WEIGHTS['time_to_value'] +
        data.get('strategic_score', 1) * 20 * WEIGHTS['strategic_fit']
    )
    return round(score, 1)

# Descriptor Mapping (Framework Source of Truth)
STRATEGIC_MAP = {
    "1: Low Alignment": 1,
    "2: Partial Alignment with BU Goals": 2,
    "3: Supports Sector Key Priorities": 3,
    "4: Strong Strategic Fit": 4,
    "5: Core Global Strategic Objective": 5
}

VALUE_MAP = {
    "1: Unclear or Marginal Value < £100k": 1,
    "2: Low but tangible value (£100k – 250k)": 2,
    "3: Moderate, business-meaningful value (£250k – 500K)": 3,
    "4: High Value, Clear Financial Impact (£500k – £1M)": 4,
    "5: Very high value (> £1M)": 5
}
```

# Awesome-Payment-Fraud-Prevention

# Top Payment Fraud Prevention Ecosystem

**Curated List of SaaS Products & Open-Source GitHub Projects**  
*Focused on Real-Time Risk Scoring, Network Intelligence & Self-Hosted Fraud Detection*  
**Last updated: March 2026**

This repository tracks notable **SaaS platforms** and **open-source projects** for **Payment Fraud Prevention**. These tools evaluate transactions, logins, and account creation events in real time—combining device fingerprints, behavioral signals, and cross-network intelligence to approve legitimate customers and block fraudsters before money moves.

**Examples** include Stripe Radar, Sift, Forter, Riskified, Signifyd, Kount, Sardine, SEON, ThreatMetrix, Feedzai, and their open-source equivalents (the category leaders and notable projects).

**Open-source emphasis**: This category has a **genuine but narrow open-source presence**, concentrated in **ML libraries for transaction scoring** rather than full fraud platforms. **fraud-shield** is the most complete open-source artifact surfaced—a production-derived Random Forest classifier for imbalanced credit card fraud datasets with balanced accuracy, probability calibration, and confidence tiers . The gap versus SaaS is **network intelligence**: Stripe Radar learns from **$1.9 trillion in annual transactions** , Sift draws on **1 trillion annual events** , and Forter leverages **1.8 billion identities** . No open-source project has comparable cross-merchant signal.

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

## Table of Contents
- [SaaS/Hosted Platforms](#saas-hosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

## SaaS/Hosted Platforms

- **[Stripe Radar](https://stripe.com/radar)**  
  AI-powered fraud prevention built into Stripe Payments—no separate API needed . **2026 expansion**: blocks high-risk transactions across **all supported payment methods** (bank debits, BNPL, crypto, digital wallets, real-time payments, cash vouchers); reduced suspected fraud by **71%** during a five-month period for businesses using Affirm, Cash App, Klarna, and PayPal . **Multi-account abuse detection**: more than **one in six sign-ups at AI companies** are linked to multi-account abuse; ElevenLabs blocks **2,000 users/day** from abusing its free tier . **Custom fraud models** detect **at least 15% more fraud** with no increase in false positives . **Best for**: Stripe merchants wanting fraud prevention without a separate vendor; Radar is already working in the background .

- **[Sift](https://sift.com/)**  
  AI-powered fraud decisioning platform with **Global Profile Intelligence**—near-real-time resolution of network identity links, plus a Global Profile widget inside the Console . **Proactive fraud attack and anomaly detection** watches for metrics outside expected baselines with clear investigation paths . **Account takeover prevention**: persistent iOS Device IDs, advanced device/bot-attack intelligence, and FIBR In-Console benchmarking . **Scale**: **1 trillion annual events** and **2.1 billion authentic digital citizens** . **Best for**: teams wanting a decisioning platform with cross-network context and AI agents for investigation.

- **[Forter](https://forter.com/)**  
  AI-native commerce protection platform leveraging **1.8 billion identities** across its global merchant network . **Products**: Fraud Management, Abuse Prevention, Account Protection, Chargeback Recovery, 3DS Recommendations/Execution, Tokenization, Payment Orchestration, and Predictive Payments Routing . **Agentic commerce**: **Agentic Orchestration** provides infrastructure for agentic transactions; **Trusted Agentic Commerce Protocol** and partnership with Google on **Agent Payments Protocol** . **Forter Prism** in-portal AI copilot accelerates investigations and generates dashboards . **Best for**: enterprise merchants wanting identity-based decisioning across the full customer lifecycle.

- **[Riskified](https://www.riskified.com/)**  
  **Chargeback Guarantee** model—pay only for approved orders that generate revenue; Riskified covers any chargebacks . **Risk Intelligence Platform** (2026 evolution) draws on **$1.5 trillion in transactions** since 2013; **identity clustering engine** connects fragmented accounts to a single resolved identity in real time . **Products**: Account Intelligence, Checkout Intelligence, Policy Intelligence, Dispute Intelligence, Identity Risk Intelligence . **Performance**: Lorna Jane reported **~95% authorization rates** and **fewer than 10 chargebacks** in six months; Rue Gilt Groupe reported **54% reduction in fraud costs** and **20% reduction in manually reviewed orders** . **Best for**: merchants wanting guaranteed approvals with chargeback liability shift.

- **[Signifyd](https://www.signifyd.com/)**  
  **Guaranteed Fraud Protection** backed by a **100% financial guarantee**—covers all fraud costs on approved orders . Powered by **950M shopper identities** and real purchase behavior . Real-time accept/reject decisions; approved orders are guaranteed against eligible fraud chargebacks . **Best for**: ecommerce retailers wanting financial guarantee on approved orders.

- **[Kount (Equifax)](https://kount.com/)**  
  **Kount 360** platform with Q2 2026 updates: **Explicit Approve Policies** for VIP/high-confidence orders, **Dynamic Decision Status Updates** for real-time re-evaluation, **Link Analysis Logic Controls** (AND/OR matching), and **Anomaly Report** for emerging threats . **Chargeback Management**: Alerts Expiration Visibility, **VAMP Calculator** for Visa Acquirer Monitoring Program risk, Order Validation Enhancements . **AML Compliance**: CDC solution with **Intelligent Match Engine** (AI/ML-driven) and flexible configurations . **Identity Proofing**: Document Verification with OCR, Direct Image Upload API, **Synthetic Identity Controls**, KBA enhancements . **Best for**: enterprises wanting fraud, chargeback, AML, and identity proofing in one platform.

- **[Sardine](https://www.sardine.ai/)**  
  **Agentic Risk Platform** bringing fraud, AML, and payments risk together . **Real-time decisions** across instant payments, ACH, wires, SEPA, FPS, cards, checks, and local methods . **Network intelligence** connects risk across identity, device, account, counterparty, and institutions . **AI agents** triage alerts, clear false positives, and draft case summaries—with human review, drift monitoring, and full audit record . **Onboarding fraud**, **Payment fraud**, **Account takeover**, **Money mules**, **AML transaction monitoring** . **Best for**: banks and fintechs wanting fraud and AML on one signal context.

- **[SEON](https://seon.io/)**  
  **Marketplace Fraud Prevention** screening both buyers and sellers in real time . **Digital footprint analysis** from email or phone—no extra fields, no added friction . **Device intelligence**, **network detection**, **behavioral signals** . **Card testing detection** through seller-initiated flows, not just buyer checkout . **Shared emails, devices, IPs, and payout details** link accounts to expose fraud rings . **Best for**: marketplaces needing buyer and seller risk scoring at signup, checkout, and payout.

- **[ThreatMetrix (LexisNexis)](https://www.threatmetrix.com/)**  
  Digital identity network with **SmartID** device fingerprinting that persists even if cookies are deleted or private browsing is used . **Digital ID** probabilistic matching . **Personas and assertions** for pass/fail conditions . **Trusted device checks** (28 days or 6 months) dramatically boost scores . **Network intelligence** crowdsourced from **5,000+ global companies** . **Best for**: enterprises wanting device intelligence and network intelligence for login and payment risk.

- **[Feedzai](https://feedzai.com/)**  
  **Farol** AI copilot in RiskOps Studio—translates complex rules into plain language, flags flaws/duplicates, accelerates defense adjustments **up to 13×**, and drafts SARs **up to 12× faster** . **Digital Trust**: pre-login protection (Identity Access Risk API), cryptographic binding (**one customer, one device**), and control over virtual agents . **Feedzai IQ Score** shared risk intelligence without exposing confidential data; **Merchant IQ Signals** cross-references behavioral patterns across institutions . **Best for**: financial institutions wanting AI-assisted fraud and AML operations with pre-login protection.

## Open-Source GitHub Projects

- **[fraud-shield](https://pypi.org/project/fraud-shield/)**  
  Open-source Python library (MIT) for **training and running fraud detection on transaction data** . Built from a **production Random Forest classifier** for credit card fraud detection on imbalanced datasets—handles class imbalance, balanced accuracy, and probability calibration . **Key features**: single `FraudDetector` class; `train()` on CSV with target column; `predict()` returns `fraud_probability`, `confidence` (high/medium/low), and `label` (FRAUD/LEGITIMATE); `predict_batch()` for DataFrames; `evaluate()` with balanced accuracy, F1 macro, ROC-AUC, confusion matrix . **Critical design choice**: uses **balanced accuracy by default** because raw accuracy is misleading—a model predicting every transaction as legitimate achieves ~99.8% accuracy while catching zero fraud . Compatible with the Kaggle Credit Card Fraud Detection dataset (284,807 transactions, 492 fraud cases, 0.17% fraud rate) . **Best for**: developers wanting a production-derived ML classifier for transaction fraud scoring without building the imbalance-handling pipeline from scratch.

### Additional Strong Open-Source Options

- **None identified beyond fraud-shield for payment fraud detection.** The search results do not surface any other open-source project with transaction fraud scoring, device intelligence, or network analysis capabilities.

**Frameworks for building custom systems**: **fraud-shield** provides a **single-model transaction classifier**—it scores individual transactions based on features like V1–V28, Amount, and Time . It does **not** provide device fingerprinting, network intelligence, account takeover detection, or cross-merchant signals. Building a self-hosted fraud platform would require: a feature store (device, behavioral, velocity signals), a real-time scoring service, case management, and rule/blocklist management. **No open-source project matches Stripe Radar's network intelligence ($1.9T annual transactions) , Sift's 1 trillion annual events , or Forter's 1.8 billion identities .**

## How to Contribute

1. Fork the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

Star the repo if you find it useful!

## Disclaimer

- This is a **community-curated** list — not exhaustive and not an endorsement.
- **Network intelligence is the moat**: Stripe Radar learns from **$1.9 trillion in annual transactions** , Sift from **1 trillion annual events** , and Forter from **1.8 billion identities** . **fraud-shield** is a single-model classifier—it scores transactions based on features you provide, with no cross-merchant signal . Open-source gives you the ML pipeline, not the network.
- **Guaranteed models shift liability**: Riskified and Signifyd offer **financial guarantees** on approved orders—if they approve a fraudulent order, they cover the cost . Open-source tools assume no liability.
- **Fraud APIs are embedded, not standalone**: Stripe Radar is already working in the background for Stripe Payments—no separate API needed . For non-Stripe merchants, a standalone fraud tool only makes sense if you have fraud patterns specific enough that a second tool adds value beyond built-in scoring .
- **AI agents are entering fraud operations**: Sardine's AI agents triage alerts and draft case summaries with human review and drift monitoring . Feedzai's Farol accelerates rule adjustments and SAR drafting . Sift's Risk Activity Agent summarizes cross-session behavior . Evaluate agent boundaries, audit trails, and human-review requirements before enabling autonomous actions.

---

**Made for fraud analysts, risk engineers, and developers evaluating payment fraud prevention infrastructure.**  
Let's be honest about the gap between open-source transaction classifiers and commercial network intelligence.

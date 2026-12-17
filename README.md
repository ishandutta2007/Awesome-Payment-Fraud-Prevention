# Awesome-Payment-Fraud-Prevention 🛡️

![Awesome Payment Fraud Prevention Banner](assets/banner.svg)

## Top Payment Fraud Prevention Ecosystem 🏆

<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a>
<a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>

<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>

**Curated List of SaaS Products & Open-Source GitHub Projects**  

*Focused on Real-Time Risk Scoring, Network Intelligence & Self-Hosted Fraud Detection*  

**Last updated: March 2026**

---

This repository tracks notable **SaaS platforms** and **open-source projects** for **Payment Fraud Prevention**. These tools evaluate transactions, logins, and account creation events in real time—combining device fingerprints, behavioral signals, and cross-network intelligence to approve legitimate customers and block fraudsters before money moves. 💳🔒

**Examples** include Stripe Radar, Sift, Forter, Riskified, Signifyd, Kount, Sardine, SEON, ThreatMetrix, Feedzai, and their open-source equivalents (the category leaders and notable projects). 🏢

**Open-source emphasis**: This category has a **genuine but narrow open-source presence**, concentrated in **ML libraries for transaction scoring** rather than full fraud platforms. **fraud-shield** is the most complete open-source artifact surfaced—a production-derived Random Forest classifier for imbalanced credit card fraud datasets with balanced accuracy, probability calibration, and confidence tiers. The gap versus SaaS is **network intelligence**: Stripe Radar learns from **$1.9 trillion in annual transactions**, Sift draws on **1 trillion annual events**, and Forter leverages **1.8 billion identities**. No open-source project has comparable cross-merchant signal. 📊

---

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites. ⭐

---

## Sector Overview & Market Dynamics 📈

The **global payment fraud prevention market** is estimated at **$45-55 billion in 2025**, projected to reach **$100+ billion by 2030** (CAGR ~15-18%), driven by rising e-commerce volumes, real-time payments adoption, and sophisticated fraud vectors (AI-generated identities, synthetic fraud, account takeover). 

The sector is **moderately concentrated**—the top 5 vendors (Stripe Radar, Sift, Forter, Riskified, Signifyd) control ~60% of enterprise revenue, but **not winner-take-all**: merchants often layer multiple solutions (e.g., Stripe Radar + dedicated ATO tool), and vertical-specific players (SEON for marketplaces, Sardine for fintechs) sustain viable niches. Network effects create moats, but switching costs are manageable for mid-market. 🎯

---

## Table of Contents 📋

- [SaaS/Hosted Platforms](#saashosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

---

## SaaS/Hosted Platforms 🏢

| Platform | Starting Price (USD) | Free Tier / Trial Limits | Company Size (Revenue/Valuation) | Description |
|----------|---------------------|-------------------------|----------------------------------|-------------|
| **[Stripe Radar](https://stripe.com/radar)** | **$0.05 per screened transaction** (included with Stripe Payments) | **Free forever** with Stripe Payments: unlimited transactions screened, ML models, rules engine, no separate contract | **Stripe: $65B valuation (2024), ~$14B revenue (2023)** | AI-powered fraud prevention built into Stripe Payments—no separate API needed. **2026 expansion**: blocks high-risk transactions across **all supported payment methods** (bank debits, BNPL, crypto, digital wallets, real-time payments, cash vouchers); reduced suspected fraud by **71%** during a five-month period for businesses using Affirm, Cash App, Klarna, and PayPal. **Multi-account abuse detection**: more than **one in six sign-ups at AI companies** are linked to multi-account abuse; ElevenLabs blocks **2,000 users/day** from abusing its free tier. **Custom fraud models** detect **at least 15% more fraud** with no increase in false positives. **Best for**: Stripe merchants wanting fraud prevention without a separate vendor; Radar is already working in the background. |
| **[Sift](https://sift.com/)** | **~$3,000/month** starting (Custom quote; ~$0.03-0.05/event at scale) | **14-day free trial**: up to 100K events, full platform access, Global Profile Intelligence, console access | **Sift: ~$1.3B valuation (2021), ~$100M+ ARR** | AI-powered fraud decisioning platform with **Global Profile Intelligence**—near-real-time resolution of network identity links, plus a Global Profile widget inside the Console. **Proactive fraud attack and anomaly detection** watches for metrics outside expected baselines with clear investigation paths. **Account takeover prevention**: persistent iOS Device IDs, advanced device/bot-attack intelligence, and FIBR In-Console benchmarking. **Scale**: **1 trillion annual events** and **2.1 billion authentic digital citizens**. **Best for**: teams wanting a decisioning platform with cross-network context and AI agents for investigation. |
| **[Forter](https://forter.com/)** | **~$5,000/month** starting (Enterprise custom; ~$0.04-0.06/transaction) | **No free tier**; **30-day paid pilot** (~$15K) with full platform, identity clustering, chargeback recovery | **Forter: ~$3B valuation (2021), ~$200M+ ARR** | AI-native commerce protection platform leveraging **1.8 billion identities** across its global merchant network. **Products**: Fraud Management, Abuse Prevention, Account Protection, Chargeback Recovery, 3DS Recommendations/Execution, Tokenization, Payment Orchestration, and Predictive Payments Routing. **Agentic commerce**: **Agentic Orchestration** provides infrastructure for agentic transactions; **Trusted Agentic Commerce Protocol** and partnership with Google on **Agent Payments Protocol**. **Forter Prism** in-portal AI copilot accelerates investigations and generates dashboards. **Best for**: enterprise merchants wanting identity-based decisioning across the full customer lifecycle. |
| **[Riskified](https://www.riskified.com/)** | **~$0.60-0.90 per approved order** (Chargeback Guarantee model; % of GMV) | **No free tier**; **90-day pilot** with revenue guarantee, full platform access, chargeback coverage on approved orders | **Riskified: ~$1.5B market cap (2024), ~$300M+ revenue** | **Chargeback Guarantee** model—pay only for approved orders that generate revenue; Riskified covers any chargebacks. **Risk Intelligence Platform** (2026 evolution) draws on **$1.5 trillion in transactions** since 2013; **identity clustering engine** connects fragmented accounts to a single resolved identity in real time. **Products**: Account Intelligence, Checkout Intelligence, Policy Intelligence, Dispute Intelligence, Identity Risk Intelligence. **Performance**: Lorna Jane reported **~95% authorization rates** and **fewer than 10 chargebacks** in six months; Rue Gilt Groupe reported **54% reduction in fraud costs** and **20% reduction in manually reviewed orders**. **Best for**: merchants wanting guaranteed approvals with chargeback liability shift. |
| **[Signifyd](https://www.signifyd.com/)** | **~1-1.5% of GMV** (Guaranteed Fraud Protection; revenue-share model) | **No free tier**; **60-day pilot** with 100% financial guarantee on approved orders, full platform | **Signifyd: ~$1.3B valuation (2021), ~$150M+ ARR** | **Guaranteed Fraud Protection** backed by a **100% financial guarantee**—covers all fraud costs on approved orders. Powered by **950M shopper identities** and real purchase behavior. Real-time accept/reject decisions; approved orders are guaranteed against eligible fraud chargebacks. **Best for**: ecommerce retailers wanting financial guarantee on approved orders. |
| **[Kount (Equifax)](https://kount.com/)** | **~$2,500/month** starting (Kount 360; custom enterprise pricing) | **No free tier**; **30-day trial** with limited event volume (10K events), core fraud + chargeback modules | **Equifax: $28B market cap (2024), $5.5B revenue**; Kount ~$200M+ ARR pre-acquisition | **Kount 360** platform with Q2 2026 updates: **Explicit Approve Policies** for VIP/high-confidence orders, **Dynamic Decision Status Updates** for real-time re-evaluation, **Link Analysis Logic Controls** (AND/OR matching), and **Anomaly Report** for emerging threats. **Chargeback Management**: Alerts Expiration Visibility, **VAMP Calculator** for Visa Acquirer Monitoring Program risk, Order Validation Enhancements. **AML Compliance**: CDC solution with **Intelligent Match Engine** (AI/ML-driven) and flexible configurations. **Identity Proofing**: Document Verification with OCR, Direct Image Upload API, **Synthetic Identity Controls**, KBA enhancements. **Best for**: enterprises wanting fraud, chargeback, AML, and identity proofing in one platform. |
| **[Sardine](https://www.sardine.ai/)** | **~$4,000/month** starting (Custom; ~$0.02-0.04/decision) | **No free tier**; **45-day pilot** with full Agentic Risk Platform, AI agents, network intelligence | **Sardine: ~$1.9B valuation (2024), ~$50M+ ARR** | **Agentic Risk Platform** bringing fraud, AML, and payments risk together. **Real-time decisions** across instant payments, ACH, wires, SEPA, FPS, cards, checks, and local methods. **Network intelligence** connects risk across identity, device, account, counterparty, and institutions. **AI agents** triage alerts, clear false positives, and draft case summaries—with human review, drift monitoring, and full audit record. **Onboarding fraud**, **Payment fraud**, **Account takeover**, **Money mules**, **AML transaction monitoring**. **Best for**: banks and fintechs wanting fraud and AML on one signal context. |
| **[SEON](https://seon.io/)** | **$299/month** (Starter: 2,500 checks); **$999/month** (Pro: 15,000 checks); Custom Enterprise | **Free forever**: **500 checks/month** (email/phone lookup, device fingerprint, IP analysis, basic rules); **30-day trial** of Pro features | **SEON: ~$200M valuation (2023), ~$20M+ ARR** | **Marketplace Fraud Prevention** screening both buyers and sellers in real time. **Digital footprint analysis** from email or phone—no extra fields, no added friction. **Device intelligence**, **network detection**, **behavioral signals**. **Card testing detection** through seller-initiated flows, not just buyer checkout. **Shared emails, devices, IPs, and payout details** link accounts to expose fraud rings. **Best for**: marketplaces needing buyer and seller risk scoring at signup, checkout, and payout. |
| **[ThreatMetrix (LexisNexis)](https://www.threatmetrix.com/)** | **~$0.02-0.04 per transaction** (Volume-tiered; ~$10K/month minimum) | **No free tier**; **30-day pilot** with SmartID device fingerprinting, Digital ID, network intelligence (5,000+ companies) | **LexisNexis Risk Solutions: ~$3B+ revenue (part of RELX, £50B market cap)** | Digital identity network with **SmartID** device fingerprinting that persists even if cookies are deleted or private browsing is used. **Digital ID** probabilistic matching. **Personas and assertions** for pass/fail conditions. **Trusted device checks** (28 days or 6 months) dramatically boost scores. **Network intelligence** crowdsourced from **5,000+ global companies**. **Best for**: enterprises wanting device intelligence and network intelligence for login and payment risk. |
| **[Feedzai](https://feedzai.com/)** | **~$15,000/month** starting (RiskOps Studio; custom enterprise) | **No free tier**; **60-day pilot** with Farol AI copilot, Digital Trust, Merchant IQ Signals, full AML suite | **Feedzai: ~$1.5B valuation (2021), ~$100M+ ARR** | **Farol** AI copilot in RiskOps Studio—translates complex rules into plain language, flags flaws/duplicates, accelerates defense adjustments **up to 13×**, and drafts SARs **up to 12× faster**. **Digital Trust**: pre-login protection (Identity Access Risk API), cryptographic binding (**one customer, one device**), and control over virtual agents. **Feedzai IQ Score** shared risk intelligence without exposing confidential data; **Merchant IQ Signals** cross-references behavioral patterns across institutions. **Best for**: financial institutions wanting AI-assisted fraud and AML operations with pre-login protection. |

*Sorted by company valuation/revenue (descending)*

---

## Open-Source GitHub Projects 💻

| Project | GitHub_Stars | Description |
|---------|-------|-------------|
| **[yzhao062/anomaly-detection-resources](https://github.com/yzhao062/anomaly-detection-resources)** | [![Stars](https://img.shields.io/github/stars/yzhao062/anomaly-detection-resources?style=social)](https://github.com/yzhao062/anomaly-detection-resources/stargazers) | Anomaly detection related books, papers, videos, and toolboxes. Last update late 2025 for LLM and VLM works! Comprehensive resource hub for fraud detection research. |
| **[benedekrozemberczki/awesome-fraud-detection-papers](https://github.com/benedekrozemberczki/awesome-fraud-detection-papers)** | [![Stars](https://img.shields.io/github/stars/benedekrozemberczki/awesome-fraud-detection-papers?style=social)](https://github.com/benedekrozemberczki/awesome-fraud-detection-papers/stargazers) | A curated list of data mining papers about fraud detection. Excellent academic reference for fraud detection algorithms and methodologies. |
| **[jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection](https://github.com/jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection)** | [![Stars](https://img.shields.io/github/stars/jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection?style=social)](https://github.com/jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection/stargazers) | This repository explores explainable deep learning models for financial fraud and anomaly detection. Focus on interpretability for regulatory compliance. |
| **[safe-graph/DGFraud](https://github.com/safe-graph/DGFraud)** | [![Stars](https://img.shields.io/github/stars/safe-graph/DGFraud?style=social)](https://github.com/safe-graph/DGFraud/stargazers) | A Deep Graph-based Toolbox for Fraud Detection. Graph neural networks for detecting fraud rings and complex patterns. |
| **[terancejiang/financial-report-minesweeper](https://github.com/terancejiang/financial-report-minesweeper)** | [![Stars](https://img.shields.io/github/stars/terancejiang/financial-report-minesweeper?style=social)](https://github.com/terancejiang/financial-report-minesweeper/stargazers) | 财报排雷工具 - A-share financial report fraud/risk detection based on Tang Chao's methodology. Chinese financial statement fraud detection. |
| **[mine-ai-xyz/mine-ai](https://github.com/mine-ai-xyz/mine-ai)** | [![Stars](https://img.shields.io/github/stars/mine-ai-xyz/mine-ai?style=social)](https://github.com/mine-ai-xyz/mine-ai/stargazers) | Open-source reference implementations for AI-enabled payment security, blockchain analytics, and fraud detection. |
| **[sethGu/FinancialFraudDataGenerator](https://github.com/sethGu/FinancialFraudDataGenerator)** | [![Stars](https://img.shields.io/github/stars/sethGu/FinancialFraudDataGenerator?style=social)](https://github.com/sethGu/FinancialFraudDataGenerator/stargazers) | F²-Gen - A open source Financial Fraud Detection Data Generator Web Application. Synthetic data generation for training fraud models. |
| **[AI4Risk/antifraud](https://github.com/AI4Risk/antifraud)** | [![Stars](https://img.shields.io/github/stars/AI4Risk/antifraud?style=social)](https://github.com/AI4Risk/antifraud/stargazers) | A repository for financial fraud detection. ML pipelines for transaction anomaly detection. |
| **[SantanderAI/gen-fraud-graph](https://github.com/SantanderAI/gen-fraud-graph)** | [![Stars](https://img.shields.io/github/stars/SantanderAI/gen-fraud-graph?style=social)](https://github.com/SantanderAI/gen-fraud-graph/stargazers) | Synthetic fraud graph generator for benchmarking graph-based fraud detection models. From Santander's AI research team. |
| **[flowlight0/talkingdata-adtracking-fraud-detection](https://github.com/flowlight0/talkingdata-adtracking-fraud-detection)** | [![Stars](https://img.shields.io/github/stars/flowlight0/talkingdata-adtracking-fraud-detection?style=social)](https://github.com/flowlight0/talkingdata-adtracking-fraud-detection/stargazers) | Solution for TalkingData AdTracking Fraud Detection Challenge. Mobile ad fraud detection with click attribution. |
| **[puneeth118/Fraud_Detection_Project](https://github.com/puneeth118/Fraud_Detection_Project)** | [![Stars](https://img.shields.io/github/stars/puneeth118/Fraud_Detection_Project?style=social)](https://github.com/puneeth118/Fraud_Detection_Project/stargazers) | An Interpretable AI (IAI) framework for fraud detection using Explainable Boosting Machines. Focus on model interpretability. |
| **[safe-graph/DGFraud-TF2](https://github.com/safe-graph/DGFraud-TF2)** | [![Stars](https://img.shields.io/github/stars/safe-graph/DGFraud-TF2?style=social)](https://github.com/safe-graph/DGFraud-TF2/stargazers) | A Deep Graph-based Toolbox for Fraud Detection in TensorFlow 2.X. TF2 port of DGFraud. |
| **[safe-graph/UGFraud](https://github.com/safe-graph/UGFraud)** | [![Stars](https://img.shields.io/github/stars/safe-graph/UGFraud?style=social)](https://github.com/safe-graph/UGFraud/stargazers) | An Unsupervised Graph-based Toolbox for Fraud Detection. Unsupervised graph learning for fraud detection. |
| **[git-disl/BERT4ETH](https://github.com/git-disl/BERT4ETH)** | [![Stars](https://img.shields.io/github/stars/git-disl/BERT4ETH?style=social)](https://github.com/git-disl/BERT4ETH/stargazers) | BERT4ETH: A Pre-trained Transformer for Ethereum Fraud Detection (WWW23). Blockchain/crypto fraud detection. |
| **[awslabs/sagemaker-graph-fraud-detection](https://github.com/awslabs/sagemaker-graph-fraud-detection)** | [![Stars](https://img.shields.io/github/stars/awslabs/sagemaker-graph-fraud-detection?style=social)](https://github.com/awslabs/sagemaker-graph-fraud-detection/stargazers) | Use Amazon SageMaker and Deep Graph Library (DGL) for Fraud Detection in Network. AWS-managed graph fraud detection. |
| **[RahulAutade2288/fraud-detection-federated](https://github.com/RahulAutade2288/fraud-detection-federated)** | [![Stars](https://img.shields.io/github/stars/RahulAutade2288/fraud-detection-federated?style=social)](https://github.com/RahulAutade2288/fraud-detection-federated/stargazers) | Federated learning that lets several banks train a shared fraud model without sharing data. Privacy-preserving fraud detection. |
| **[Hazrat-Ali9/Credit-Card-Fraud-Detection](https://github.com/Hazrat-Ali9/Credit-Card-Fraud-Detection)** | [![Stars](https://img.shields.io/github/stars/Hazrat-Ali9/Credit-Card-Fraud-Detection?style=social)](https://github.com/Hazrat-Ali9/Credit-Card-Fraud-Detection/stargazers) | Credit card fraud detection using various ML algorithms on the Kaggle dataset. Classic benchmark implementation. |
| **[ellisvalentiner/credit-card-fraud](https://github.com/ellisvalentiner/credit-card-fraud)** | [![Stars](https://img.shields.io/github/stars/ellisvalentiner/credit-card-fraud?style=social)](https://github.com/ellisvalentiner/credit-card-fraud/stargazers) | Analysis of credit card fraud data. Exploratory data analysis and modeling on fraud datasets. |
| **[cloudacademy/fraud-detection](https://github.com/cloudacademy/fraud-detection)** | [![Stars](https://img.shields.io/github/stars/cloudacademy/fraud-detection?style=social)](https://github.com/cloudacademy/fraud-detection/stargazers) | Fraud Detection model build with Python (numpy, scipy, pandas, scikit-learn), basic ML pipeline for fraud scoring. |
| **[phuchoang2603/payment-gateway-fraud-detection](https://github.com/phuchoang2603/payment-gateway-fraud-detection)** | [![Stars](https://img.shields.io/github/stars/phuchoang2603/payment-gateway-fraud-detection?style=social)](https://github.com/phuchoang2603/payment-gateway-fraud-detection/stargazers) | Scalable realtime payment gateway fraud detection system. Streaming architecture for real-time fraud scoring. |

*Sorted by GitHub_Stars (descending). Each badge links to the repo's stargazers page.*

---

## How to Contribute 🤝

1. Fork the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

Star the repo if you find it useful! ⭐

---

## Disclaimer ⚠️

- This is a **community-curated** list — not exhaustive and not an endorsement.
- **Network intelligence is the moat**: Stripe Radar learns from **$1.9 trillion in annual transactions**, Sift from **1 trillion annual events**, and Forter from **1.8 billion identities**. **fraud-shield** is a single-model classifier—it scores transactions based on features you provide, with no cross-merchant signal. Open-source gives you the ML pipeline, not the network.
- **Guaranteed models shift liability**: Riskified and Signifyd offer **financial guarantees** on approved orders—if they approve a fraudulent order, they cover the cost. Open-source tools assume no liability.
- **Fraud APIs are embedded, not standalone**: Stripe Radar is already working in the background for Stripe Payments—no separate API needed. For non-Stripe merchants, a standalone fraud tool only makes sense if you have fraud patterns specific enough that a second tool adds value beyond built-in scoring.
- **AI agents are entering fraud operations**: Sardine's AI agents triage alerts and draft case summaries with human review and drift monitoring. Feedzai's Farol accelerates rule adjustments and SAR drafting. Sift's Risk Activity Agent summarizes cross-session behavior. Evaluate agent boundaries, audit trails, and human-review requirements before enabling autonomous actions.

---

---

**Made for fraud analysts, risk engineers, and developers evaluating payment fraud prevention infrastructure.**

Let's be honest about the gap between open-source transaction classifiers and commercial network intelligence. 🎯

---

## Star History 📊

[![Star History Chart](https://www.star-history.com/svg?repos=ishandutta2007/Awesome-Payment-Fraud-Prevention&type=date&legend=top-left)](https://www.star-history.com/#ishandutta2007/Awesome-Payment-Fraud-Prevention&type=date&legend=top-left)

---

## Support ❤️

If you find this repository helpful, please consider supporting it:

- ⭐ **Star** this repository
- 🍴 **Fork** it for your own use
- 🔗 **Share** it with your network
- ☕ **Buy me a coffee** via [GitHub Sponsors](https://github.com/sponsors/ishandutta2007)

Thank you for your support! Your contributions help keep this list updated and maintained. 🙏

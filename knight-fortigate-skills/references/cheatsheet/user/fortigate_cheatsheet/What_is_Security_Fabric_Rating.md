---
topic: "What is Security Fabric Rating"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What is Security Fabric Rating

🏅 What is Security Fabric Rating?
Security Fabric Rating is an automated, visual scoring system that measures how well your Fortinet Security Fabric is secured, configured, and optimized.
It’s your “network security report card”—right inside FortiManager.
📊 Where to Find It?
Path: Fabric View > Security Rating
You select which Security Fabric or device group to evaluate (e.g., Local-FortiGate).
Click “Run Now” to update the score.
🏆 Three Major Scorecards
1. Security Posture
Purpose:
Evaluates overall configuration strength and detects best practice violations.
Score Meaning:
The higher the score, the better your security posture (A is excellent, F is failing).
Sub-categories:
Audit Logging & Monitoring
Endpoint Management
Fabric Security Hardening
Firmware & Subscriptions
FortiGuard Outbreak Detection
Network Design & Policies
Threat & Vulnerability Management
How to Use:
Quickly spot the weakest areas in your deployment (e.g., “F” in logging means you’re missing crucial audit logs).
Use this to prioritize which best practices to implement.
2. Fabric Coverage
Purpose:
Measures how widely and deeply Security Fabric features are deployed in your network.
Score Meaning:
“A” = Nearly all endpoints and segments are covered by fabric security features.
“F” = Huge gaps in your security coverage.
Sub-categories:
Audit Logging & Monitoring
Firmware & Subscriptions
Network Design & Policies
Threat & Vulnerability Management
How to Use:
Pinpoint which parts of your network are “unseen” by Fabric—ideal for expanding zero trust, segmentation, and coverage.
Executive summary for compliance reporting.
3. Optimization
Purpose:
Evaluates if your Fortinet deployment is taking full advantage of platform features.
Score Meaning:
“A” = Best use of features (like automation, sandboxing, cloud integration).
“F” = Features not being used to their potential.
How to Use:
Identifies opportunities for tuning, automation, and future-proofing your deployment.

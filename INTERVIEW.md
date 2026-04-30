# Engineering Manager Technical Assessment

## Overview

This assessment evaluates your ability to:
- Debug production systems
- Identify performance and reliability issues
- Reason about system architecture
- Review code and incidents critically
- Design scalable enterprise systems

You are not expected to perfect the system—focus on **thinking, prioritization, and reasoning under uncertainty**.

---

# Total Duration
- Question 1: 20 mins  
- Question 2: 10–15 mins  
- Question 3: 10–15 mins  

---

# QUESTION 1 — SIMULATED PRODUCTION SYSTEM (20 mins)

## Context

You are given a small **microservice-based system running in Docker**.

The system includes:
- Two Flask-based services
- Basic logging (with noise)
- A minimal metrics endpoint
- A simple CI/CD pipeline
- Known issues (not disclosed upfront)

---

## Tasks

### 1. System Startup
- Start the system using Docker
- Verify both services are running correctly

---

### 2. System Diagnosis
- Based on logs and metrics:
  - Describe what is going wrong in the system
  - Identify abnormal behavior patterns

---

### 3. Root Cause Analysis
- Identify the most likely root cause(s) of system degradation
- Explain how you would isolate:
  - Service A issues
  - Service B issues
  - infrastructure or network issues

---

### 4. Code Review (Service B)
- Review Service B code
- Explain:
  - Performance issues
  - Time complexity
  - Scalability concerns

---

### 5. Reliability Improvements
Propose **3–5 changes** to make the system production-ready.

Include:
- High availability improvements
- Fault tolerance strategies
- Observability improvements

---

# QUESTION 2 — CODE + INCIDENT + ARCHITECTURE REVIEW

You are given:
- A messy pull request (codebase)
- An incident report
- A system architecture diagram

---

## Task A — Pull Request Review

- Identify at least **5 issues in the code**
- Which issues are **highest priority and why**
- Suggest improvements or refactoring
- Would you approve this PR? Explain why or why not

---

## Task B — Incident Report Review

- What is missing or inadequate in the report?
- Rewrite it into a **proper incident report structure**
- What engineering actions would you take after this incident?

---

## Task C — Architecture Review

- What are the main risks in the architecture?
- What would fail under high load?
- What would you fix first?
- How would you redesign this system for production?

---

# QUESTION 3 — HIGH-LEVEL ARCHITECTURE DESIGN

## Context

Design a **reliable ERP system used by multiple companies (multi-tenant system)**.

The system includes:
- Payroll
- Inventory
- Procurement
- Reporting

---

## Tasks

### 1. System Design
Work through a high-level architecture for this ERP system.

---

### 2. Components
- What components/services would you create?
- What responsibilities does each service have?

---

### 3. System Interaction
- How do these services interact?
- Would you use sync or async communication? Why?

---

### 4. Reliability & Scaling Considerations
- How would you ensure scalability?
- How would you handle failures between services?
- How would you ensure data consistency across modules?

---

# EVALUATION NOTES

We are evaluating:
- System thinking
- Debugging approach
- Architectural maturity
- Prioritization
- Communication clarity
- Real-world engineering judgment

---

# IMPORTANT

You are NOT expected to:
- Fully refactor the system
- Write production-grade code
- Solve every issue completely

We care about:
> how you think, not just what you fix

---
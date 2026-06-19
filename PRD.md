# PRD – Assignment 05: CrewAI Multi-Agent System

## Project Title

SmartTech Solutions – AI Consulting Crew

## Project Overview

This project presents a CrewAI-based multi-agent system that simulates an AI consulting company. The system receives a client request and processes it through four specialized agents working in a sequential workflow.

The purpose of the project is to demonstrate how AI agents can be organized like employees in a company, where each agent has a defined role, goal, backstory, and task.

## Business Problem

Many small businesses want to use AI, application development, and digital marketing, but they do not know how to translate a general idea into a practical plan.

The system solves this problem by dividing the work between four agents:

1. CEO / Manager
2. Marketing Manager
3. Development Manager
4. Customer Success Manager

## Target User

The target user is a small or medium business owner who wants to understand how AI and digital solutions can improve business operations.

## Main Goal

The main goal is to transform a general business request into a structured recommendation that includes:

- Business analysis
- Marketing strategy
- Technical development plan
- Final customer recommendations

## Agents

### Agent 1 – CEO / Manager

Responsible for analyzing the client’s business situation and defining the main strategic direction.

### Agent 2 – Marketing Manager

Responsible for creating a digital marketing strategy based on the business analysis.

### Agent 3 – Development Manager

Responsible for creating a technical implementation plan for AI services and application development.

### Agent 4 – Customer Success Manager

Responsible for combining all previous outputs into final recommendations for the client.

## Workflow

The workflow is sequential:

```text
Client Request
→ CEO / Manager
→ Marketing Manager
→ Development Manager
→ Customer Success Manager
→ Final Customer Report
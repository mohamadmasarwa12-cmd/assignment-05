# Assignment 05 – CrewAI Multi-Agent System

## Project Title

SmartTech Solutions – AI Consulting Crew

## Project Overview

This project implements a CrewAI-based multi-agent system that simulates an AI consulting company. The system receives a business request from a client and processes it through four specialized agents working in a sequential workflow.

The project demonstrates how autonomous AI agents can be organized like a small company, where each agent has a specific role, goal, and responsibility.

## Business Scenario

A small business wants to use AI services, application development, and digital marketing in order to improve customer service, automate daily work, and attract more clients online.

SmartTech Solutions analyzes this request and creates a structured recommendation through four agents.

## Agents

1. **CEO / Manager**  
   Analyzes the client’s business needs and defines the main strategic direction.

2. **Marketing Manager**  
   Creates a digital marketing strategy based on the business analysis.

3. **Development Manager**  
   Builds a technical implementation plan for AI services and application development.

4. **Customer Success Manager**  
   Combines all previous outputs into final recommendations for the client.

## Workflow

The system uses a sequential CrewAI process:

```text
Client Request
↓
CEO / Manager
↓
Marketing Manager
↓
Development Manager
↓
Customer Success Manager
↓
Final Customer Report
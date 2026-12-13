# -AuraGen---Self-Healing-Generative-UI-via-Cognitive-Load-
An AI-Powered Adaptive User Interface Based on Cognitive Load Analysis

1.Project Overview

AuraGen (Self-Healing Generative UI) is an intelligent, adaptive user interface system designed to improve user experience by detecting frustration and cognitive overload during interaction with complex digital forms.

The system analyzes user interaction patterns such as mouse velocity, hesitation time, rage clicks, and click errors to calculate a Cognitive Load Score.

Based on the detected cognitive load, AuraGen dynamically adapts the user interface. When the system identifies high frustration, it transforms a traditional financial form into a simplified conversational wizard, making the interaction easier and more user-friendly.

2.Problem Statement

Traditional financial forms often contain multiple fields and complex input requirements, which can lead to:

User frustration and confusion.

Increased interaction errors.

Longer form completion time.

Cognitive overload.

Poor user experience.

AuraGen addresses these challenges by identifying interaction difficulties and automatically adapting the interface to simplify the user's journey.

3. Proposed Solution

AuraGen introduces a self-healing interface that:

Tracks user interaction behaviour.

Calculates cognitive load using interaction metrics.

Analyzes the user's frustration level.

Recommends an appropriate interface adaptation.

Generates a simplified conversational UI when high frustration is detected.

4. System Architecture

The project consists of the following major modules:

1. Friction Engine

Tracks mouse velocity.

Measures hesitation time.

Detects rage clicks.

Counts click errors.

Calculates the Cognitive Load Score.

2. Cognitive Analyzer

Classifies user behaviour into three categories:

Normal: User interacts without significant difficulty.

Moderate Friction: User experiences some interaction difficulties.

High Frustration: User experiences significant interaction difficulties.

3. AI Agent

Evaluates the user's interaction status.

Determines the appropriate UI configuration.

Generates a simplified conversational wizard for high-frustration scenarios.

Provides a standard form for normal interaction.

4. Dynamic UI Generator

Renders the generated interface.

Supports adaptive UI configurations.

Provides an interactive user interface.

5. Streamlit Web Application

Displays the cognitive load dashboard.

Provides interaction settings.

Shows user behaviour analysis.

Displays the dynamically adapted financial form.

      Project Workflow

User Interaction
       |
       v
  Friction Engine
       |
       v
Cognitive Load Score
       |
       v
 Cognitive Analyzer
       |
       v
  User Status
       |
       v
     AI Agent
       |
       v
 UI Configuration
       |
       v
 Dynamic UI Generator
       |
       v
 Adaptive User Interface
       |
       v
 Standard Form / Conversational Wizard

  Technologies Used

Technology

Purpose

Python

Core development

Streamlit

Web application

Pandas

Data handling

Matplotlib

Data visualization

NumPy

Numerical computation

Scikit-learn

Machine learning extensions

Jupyter Notebook

Experimentation

FastAPI

Backend API extension

WebSockets

Real-time communication extension

LangChain

AI agent integration extension

OpenAI API

LLM integration extension

Some technologies are intended for future integration and may not yet be active in the current implementation.

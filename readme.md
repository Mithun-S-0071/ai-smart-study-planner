Studix – AI-Powered Smart Study Planner

Studix is a full-stack web application designed to help students organize their studies more effectively by combining task management, syllabus tracking, AI assistance, and AI-generated assessments.

Unlike a traditional study planner, Studix verifies learning by generating AI-powered mock tests before allowing students to mark study tasks as completed.

Features
User Authentication
User Registration
Secure Login
Session Management
Subject Management
View semester subjects
Browse unit-wise syllabus
View practical experiments
Add topics directly to the study planner
Smart Study Planner
Add study tasks
Set deadlines
Assign task priorities
View pending and completed tasks
AI Study Assistant
Answer academic questions
Explain concepts
Assist with exam preparation
Generate study plans
AI Mock Test
Generates 10 MCQ questions automatically
Theory subjects receive concept-based questions
Practical subjects receive scenario-based questions
Instant evaluation
Displays correct and incorrect answers
Shows the correct answer for every incorrect response
Learning Validation
Students must score 6/10 or above
Only then is the study task marked as Completed
Prevents completing tasks without understanding the topic
Firebase Integration
Stores user accounts
Stores subjects
Stores study tasks
Stores AI mock test results
Tracks student learning progress
Technology Stack
Frontend
HTML5
CSS3
JavaScript
Backend
Python
Flask
Flask-CORS
Database
Firebase Firestore
Artificial Intelligence
Google Gemini API (Gemini 2.5 Flash)
Project Structure
Studix
│
├── frontend
│   ├── html
│   ├── css
│   ├── js
│   └── img
│
├── backend
│   ├── controllers
│   ├── models
│   ├── routes
│   ├── firebase
│   └── run.py
│
├── llm_server.py
├── requirements.txt
└── README.md
Workflow
Register/Login
      │
      ▼
Dashboard
      │
      ▼
View Subjects
      │
      ▼
Select Topic
      │
      ▼
Add Task
      │
      ▼
Study Topic
      │
      ▼
Generate AI Mock Test
      │
      ▼
Answer 10 Questions
      │
      ▼
Score Evaluation
      │
      ▼
Score ≥ 6 ?
   ┌──────────────┐
   │              │
 Yes            No
   │              │
   ▼              ▼
Task          Retry Test
Completed
   │
   ▼
Results Stored in Firebase
Future Enhancements
Personalized AI study recommendations
Adaptive difficulty based on previous scores
Leaderboard and achievement system
Attendance tracking
Calendar synchronization
Email reminders
Learning analytics dashboard

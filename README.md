<p align="center">
  <img src="./assets/editor.svg" alt="Skanda, MERN full-stack developer, MCA student at PES University" width="100%">
</p>

## `GET /about`

Hey, I'm **Skanda G** 👋 an MCA student at PES University. I build web apps end to end: login, database, real-time sync and a UI that works on a phone. Then I put them in Docker and get them running on AWS.

```json
{
  "status": 200,
  "location": "Bengaluru, India",
  "focus": ["Full-stack (MERN)", "Real-time apps", "Cloud deployment"],
  "foundations": ["DSA", "OOP", "DBMS", "Agile"],
  "lookingFor": "Software Developer role"
}
```

## `GET /stack`

| Layer | Tools |
| --- | --- |
| Languages | <img src="https://skillicons.dev/icons?i=java,python,js" height="40" alt="Java, Python, JavaScript"> + SQL |
| Frontend | <img src="https://skillicons.dev/icons?i=react,html,css" height="40" alt="React, HTML5, CSS3"> |
| Backend | <img src="https://skillicons.dev/icons?i=nodejs,express" height="40" alt="Node.js, Express"> + Socket.IO, REST APIs |
| Data | <img src="https://skillicons.dev/icons?i=mongodb,mysql" height="40" alt="MongoDB, MySQL"> |
| Ship | <img src="https://skillicons.dev/icons?i=docker,aws,git,github,vscode" height="40" alt="Docker, AWS, Git, GitHub, VS Code"> |

## `GET /projects`

### ⚡ Real-Time Collaborative Code Editor
Many people, one file, synced live. Built with Socket.IO, containerized with multi-stage Docker builds and deployed on AWS EC2.

```mermaid
flowchart LR
    A[👩‍💻 User A] <-->|WebSocket| S
    B[👨‍💻 User B] <-->|WebSocket| S
    subgraph EC2[AWS EC2 + Docker]
        S[Node + Express + Socket.IO]
    end
```

### 🧳 Travel Mate
A MERN travel planner with authentication and protected routes. Plan trips, manage itineraries and explore destinations on any screen.

### 🍱 Food Waste Redistribution System
Connects people with surplus food to people who can use it, through donation request and matching workflows. `React` `Node` `Express` `MongoDB`

## `GET /devops-lab`

Where I practise getting code from commit to production:

- [contoso-cicd](https://github.com/skanda1112/contoso-cicd): CI/CD pipeline work
- [blue-green-demo](https://github.com/skanda1112/blue-green-demo): blue-green deployment
- [secure-pipeline-demo](https://github.com/skanda1112/secure-pipeline-demo-217): pipeline security
- [gitflow-secure-demo](https://github.com/skanda1112/gitflow-secure-demo): GitFlow branching

## `POST /connect`

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://linkedin.com/in/skanda-g-75b844255)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:skandag3158@gmail.com)

<p align="center"><code>res.end("Thanks for visiting. Let's build something.")</code></p>

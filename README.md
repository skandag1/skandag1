<p align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:022c22,50:065f46,100:0f766e&height=220&section=header&text=Yo,%20I'm%20Skanda&fontSize=44&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Full-Stack%20%2B%20ML%20%2B%20Cloud%20Computing%20%2B%20DevOps%20%7C%20From%20localhost%20to%20live&descAlignY=57&descSize=16" width="100%">
</p>

<p align="center">
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=2DD4BF&center=true&vCenter=true&width=700&lines=Winner+%7C+Exceptions+2026+Hackathon;Final-year+MCA+%40+PES+University;Supply+chains%2C+explainable+ML%2C+real-time+apps;Docker+it.+Deploy+it.+Ship+it." alt="Typing intro">
</p>

---

## About me

I'm a final-year MCA student at PES University who builds products from the database to the deployment. My recent work covers a supply chain control tower, an explainable AI trading platform and a real-time collaborative editor, all taken from idea to a running system. I'm looking for a **Software Developer** role.

> *"Works on my machine" is where the job starts.*

| | |
| --- | --- |
| 🏆 | Winner, **Exceptions 2026 Hackathon** at RV College of Engineering |
| 🎯 | Looking for Software Developer roles |
| 🛠️ | React → Node / FastAPI → Postgres / MongoDB → Docker → Cloud |
| 🧠 | ML that explains itself: ensembles, walk-forward validation, SHAP |
| ⚙️ | Familiar with CI/CD, Azure, Jenkins and Kubernetes |

<img src="./assets/editor.svg" alt="Animated code editor introducing Skanda" width="100%">

---

## Tech I actually use

**Languages**<br>![Java](https://img.shields.io/badge/Java-000000?style=for-the-badge&logo=openjdk&logoColor=F89820) ![Python](https://img.shields.io/badge/Python-000000?style=for-the-badge&logo=python&logoColor=3776AB) ![JavaScript](https://img.shields.io/badge/JavaScript-000000?style=for-the-badge&logo=javascript&logoColor=F7DF1E) ![SQL](https://img.shields.io/badge/SQL-000000?style=for-the-badge&logo=mysql&logoColor=4479A1)

**Web**<br>![React](https://img.shields.io/badge/React-000000?style=for-the-badge&logo=react&logoColor=61DAFB) ![Vite](https://img.shields.io/badge/Vite-000000?style=for-the-badge&logo=vite&logoColor=646CFF) ![Node.js](https://img.shields.io/badge/Node.js-000000?style=for-the-badge&logo=nodedotjs&logoColor=5FA04E) ![Express](https://img.shields.io/badge/Express-000000?style=for-the-badge&logo=express&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-000000?style=for-the-badge&logo=fastapi&logoColor=009688) ![Socket.IO](https://img.shields.io/badge/Socket.IO-000000?style=for-the-badge&logo=socketdotio&logoColor=white)

**ML & AI**<br>![XGBoost](https://img.shields.io/badge/XGBoost-000000?style=for-the-badge&logo=xgboost&logoColor=white) ![LightGBM](https://img.shields.io/badge/LightGBM-000000?style=for-the-badge&logo=lightgbm&logoColor=white) ![CatBoost](https://img.shields.io/badge/CatBoost-000000?style=for-the-badge&logo=catboost&logoColor=white) ![SHAP](https://img.shields.io/badge/SHAP-000000?style=for-the-badge&logo=python&logoColor=white) ![NetworkX](https://img.shields.io/badge/NetworkX-000000?style=for-the-badge&logo=python&logoColor=white) ![Gemini API](https://img.shields.io/badge/Gemini_API-000000?style=for-the-badge&logo=googlegemini&logoColor=8E75B2)

**Data**<br>![MongoDB](https://img.shields.io/badge/MongoDB-000000?style=for-the-badge&logo=mongodb&logoColor=47A248) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-000000?style=for-the-badge&logo=postgresql&logoColor=4169E1) ![Supabase](https://img.shields.io/badge/Supabase-000000?style=for-the-badge&logo=supabase&logoColor=3FCF8E) ![MySQL](https://img.shields.io/badge/MySQL-000000?style=for-the-badge&logo=mysql&logoColor=4479A1)

**Cloud & DevOps**<br>![Docker](https://img.shields.io/badge/Docker-000000?style=for-the-badge&logo=docker&logoColor=2496ED) ![AWS EC2](https://img.shields.io/badge/AWS_EC2-000000?style=for-the-badge&logo=amazonec2&logoColor=FF9900) ![Cloudflare R2](https://img.shields.io/badge/Cloudflare_R2-000000?style=for-the-badge&logo=cloudflare&logoColor=F38020) ![Jenkins](https://img.shields.io/badge/Jenkins-000000?style=for-the-badge&logo=jenkins&logoColor=D24939) ![Azure Bicep](https://img.shields.io/badge/Azure_Bicep-000000?style=for-the-badge&logo=microsoftazure&logoColor=0078D4) ![Git](https://img.shields.io/badge/Git-000000?style=for-the-badge&logo=git&logoColor=F05032)

---

## Featured projects

### 🏆 No Cap Delivery: Supply Chain Control Tower
**Winner, Exceptions 2026 Hackathon (RV College of Engineering)** · [Live demo](https://rv-exceptions.onrender.com)

A multi-tenant platform for warehouse stock and deliveries, built as a co-developer.

- Role-based access with row-level data isolation between tenants
- Live driver GPS tracking with stale-signal alerts and photo proof, with separate inbound (supplier) and outbound (customer) workflows
- **XGBoost** for ETA and delivery risk, **NetworkX** for multi-stop routing, demand forecasting that flags stockouts
- A **Gemini 2.5** assistant that answers delay, stock and purchase order questions from live workspace data

`Supabase (PostgreSQL)` `Cloudflare R2` `XGBoost` `NetworkX` `Gemini 2.5`

### 📈 XAI-Trade: Explainable AI Stock Analysis and Paper Trading
**MCA Capstone**

A full-stack platform with technical analysis, BUY / HOLD / SELL signals and paper trading across 12 NSE equities.

```mermaid
flowchart LR
    D[14,244 daily records] --> F[12 scale-free indicators]
    F --> V[Chronological 80/20 split<br/>+ 4-fold walk-forward]
    V --> E[Soft-voting ensemble<br/>LightGBM · CatBoost · XGBoost]
    E --> H{HOLD override<br/>low confidence or disagreement}
    H --> S[Plain-English SHAP explanation]
```

- Walk-forward validation to keep future data out of training
- Stale-while-revalidate price caching and scheduled news sentiment analysis
- JWT authentication and atomic ledger updates

`Python` `FastAPI` `React 19` `Vite` `MongoDB` `LightGBM` `CatBoost` `XGBoost` `SHAP` `yfinance`

### ⚡ Real-Time Collaborative Code Editor
Many people, one file, synced live over WebSockets. Multi-stage Docker builds give consistent environments, and it runs on AWS EC2 with configured networking, ports and Security Groups.

```mermaid
flowchart LR
    A[👩‍💻 User A] <-->|WebSocket| S
    B[👨‍💻 User B] <-->|WebSocket| S
    subgraph EC2[AWS EC2 + Docker]
        S[Node + Express + Socket.IO]
    end
```

`Node.js` `Express` `Socket.IO` `Docker` `AWS EC2`

---

## DevOps lab

Where I practise getting code from commit to production:

- [contoso-cicd](https://github.com/skandag1/contoso-cicd): CI/CD pipeline work
- [blue-green-demo](https://github.com/skandag1/blue-green-demo): blue-green deployment
- [secure-pipeline-demo](https://github.com/skandag1/secure-pipeline-demo-217): pipeline security
- [gitflow-secure-demo](https://github.com/skandag1/gitflow-secure-demo): GitFlow branching

---

## Shipping log

Some profiles have a snake. Mine has a cargo ship, because commits are meant to be shipped. It sails over my recent contributions, redrawn daily by GitHub Actions.

![Cargo ship sailing over my contribution grid](./assets/ship.svg)

---

## GitHub stats

![My GitHub stats](./assets/stats.svg)

---

## Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-065f46?style=for-the-badge)](https://linkedin.com/in/skanda-g-75b844255)
[![Email](https://img.shields.io/badge/Email-065f46?style=for-the-badge&logo=gmail&logoColor=white)](mailto:skandag3158@gmail.com)
[![Live demo](https://img.shields.io/badge/No_Cap_Delivery-065f46?style=for-the-badge&logo=render&logoColor=white)](https://rv-exceptions.onrender.com)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:022c22,50:065f46,100:0f766e&height=120&section=footer" width="100%">

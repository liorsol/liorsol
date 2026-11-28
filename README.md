<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Lior Solomon: Senior Infrastructure & DevOps Engineer, Full-Stack Developer, AI-assisted infrastructure">
</picture>

**Senior Infrastructure & DevOps Engineer · Full-Stack Developer · AI-assisted infrastructure**

📍 Israel, open to remote · [LinkedIn](https://www.linkedin.com/in/liorsol) · [lior@liorsolomon.com](mailto:lior@liorsolomon.com)

---

18 years in software, the last 8 at [Optibus](https://www.optibus.com/), a public-transport planning
platform used in 10,000+ cities. I started there as a full-stack developer on the product's most
complex areas, became the company's MongoDB focal point, and joined the infrastructure team
managing AWS, CI/CD, cost and incident response.

I came to infrastructure from full stack: I've shipped product APIs and real-time backends, and managed the clusters, databases and pipelines they run on. I'm looking for senior infrastructure, DevOps, platform or full-stack roles.

## ⚡ Highlights

| Area | What I did |
|---|---|
| 🗄️ **Multi-tenancy re-architecture** | ~40,000 per-customer MongoDB collections consolidated into ~100 shared ones, migrated customer by customer with a fast revert path |
| ⬆️ **Upgrade sweeps** | MongoDB 4.4 → 8.0 · EKS 1.31 → 1.36 on 6+ clusters · Node.js 10 → 20 |
| 🔁 **CI/CD** | Author of the Jenkins shared-library framework used by 4 product repos; hardened the production data-migration pipeline (mandatory revert, risk-level approval, status-page gate) |
| 💸 **FinOps** | Showed 78% of built container images were never deployed; cut regional registry storage 32%; moved databases off paid AWS Extended Support |
| 🤖 **AI-assisted infrastructure** | Claude Code skills that run operational runbooks behind explicit approval gates; scheduled read-only agents for platform health and cost; MCP connectors for Jenkins, Elastic, MongoDB and DoiT |
| 🧭 **Modernization** | ~2,600 CoffeeScript files moved to JavaScript with codemods; ~70% of the backend moved to TypeScript |
| 🧯 **Incidents** | Incident lead and RCA author for P1 production outages |

## 🛤️ The road here

```mermaid
%%{init: {'theme':'base','themeVariables':{'lineColor':'#94a3b8','cScale0':'#8a93a6','cScaleLabel0':'#ffffff','cScale1':'#6366f1','cScaleLabel1':'#ffffff','cScale2':'#d99a00','cScaleLabel2':'#1f2937','cScale3':'#2d5be3','cScaleLabel3':'#ffffff'}}}%%
timeline
    2004 : B.Sc. Software Engineering, Ben-Gurion University
    2007 : IBM, Software Engineer
    2016 : FinTier, Senior Full-Stack Developer
    2018 : Optibus, Senior Full Stack Developer
    2022 : Optibus, Senior Infrastructure & DevOps Engineer
```

- **Optibus**, 2018–2026. Senior Infrastructure & DevOps Engineer (2022–2026): EKS with Karpenter
  and Bottlerocket, MongoDB Atlas, Aurora, Jenkins / GitHub Actions / CircleCI. Before that, Senior
  Full Stack Developer (2018–2021): designed and built the client-facing External API server
  (TypeScript, Express, OpenAPI via tsoa) and owned the ShareDB real-time collaboration backend.
- **FinTier**, 2016–2018. Senior Full-Stack Developer: Node.js, MongoDB and RabbitMQ behind a
  React/Redux front end; payment flows across banks, M-Pesa, AML, ID verification and Braintree.
- **IBM**, 2007–2016. Software Engineer: SIP presence server and a J2EE messaging platform on
  WebSphere, Web 2.0 tooling, hybrid mobile on Worklight. Named inventor on the patent publication
  *Method and system for automatic emergency team building*.

## 🧰 What I work with

- **AI tooling**: Claude Code (skills, subagents, agentic workflows), MCP, AI-assisted code migration
- **Cloud & Kubernetes**: AWS (EKS, EC2, S3, ECR, CloudFront, IAM, Lambda, RDS/Aurora), Kubernetes, Karpenter, Helm, Docker, Bottlerocket, Cloudflare Workers + D1
- **CI/CD & IaC**: Jenkins (shared libraries, Groovy), GitHub Actions, CircleCI, Pulumi, AWS CDK
- **Data**: MongoDB / Atlas, PostgreSQL / Aurora, Redis, RabbitMQ
- **Observability**: Elastic, Sentry, Grafana, Prometheus
- **Full stack**: Node.js, Express, TypeScript, REST/OpenAPI, ShareDB real-time, React/Redux, Ember
- **Languages**: JavaScript, TypeScript, Groovy, Bash, SQL, Python

## 🛠️ Side projects

- 🔐 **[One-time secret sharing](https://github.com/liorsol/one-time-password)**: client-side AES-256-GCM encryption on AWS Lambda + DynamoDB, deployed with CDK.
- 🏦 **KidsBank**: TypeScript PWA on Cloudflare Workers + D1 with web push, built through spec-driven AI agent sessions with an independent AI code review on every cycle.
- 🗺️ **Office map**: Chrome extension with live room availability from Google Calendar, published on the Chrome Web Store.

---

<sub>This repository holds only this profile page. My personal projects live in their own repositories.</sub>

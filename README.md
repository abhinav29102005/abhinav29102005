<img src="assets/hero.svg" width="100%" alt="Abhinav Kumar Singh. I build backends and distributed systems, and I like finding out how they fail. Illustration: three copies of a log. One replica is killed after entry 6, restarts, and replays what it missed.">

I'm a third-year Computer Engineering student at Thapar Institute in Patiala, graduating in 2028. Most of what I build is about keeping software correct when something goes wrong: a node dies, a worker is killed mid-task, or an AI agent runs a command it shouldn't.

**[Portfolio](https://abhinavkumarsingh.tech)** &nbsp;·&nbsp; **[LinkedIn](https://linkedin.com/in/bigboyaks)** &nbsp;·&nbsp; **[Email](mailto:asingh2910.official@gmail.com)**

## Projects

<a href="https://github.com/abhinav29102005/kamish"><img src="assets/kamish.svg" width="100%" alt="Kamish: event streaming that obeys data residency rules. An event from India is replicated to the EU and refused for the US by policy."></a>

A multi-region event streaming prototype in Rust. Signed residency policies decide which regions an event may enter, three replicas agree before a write counts, and every decision goes into a hash-chained audit log. 11 crates, 260+ tests.

[Code](https://github.com/abhinav29102005/kamish) · [Video demo](https://www.youtube.com/watch?v=o3i1Oi4AiYA) · [npm](https://www.npmjs.com/package/kamish)

<br>

<a href="https://github.com/abhinav29102005/rewind"><img src="assets/rewind.svg" width="100%" alt="Rewind: approval and undo for AI agents. docker ps runs, docker stop is snapshotted and then runs, docker rm -f waits for approval."></a>

An MCP server that sits between an AI agent and your machine. Safe commands run, reversible ones get a git snapshot first, and destructive ones wait for a person. Works with Claude Desktop, Cursor, VS Code and Windsurf.

[Code](https://github.com/abhinav29102005/rewind) · [Docs and simulator](https://rewind.abhinavkumarsingh.tech)

<br>

<a href="https://github.com/abhinav29102005/ripple"><img src="assets/ripple.svg" width="100%" alt="Ripple: a task queue for agents, stored in a graph. Tasks depend on each other: ingest, trace, three quantify tasks in parallel, then brief."></a>

Coordinates a group of agents tracing what a retracted medical study affects. In the benchmark, 16 workers claimed 500 tasks with no task claimed twice (p95 35.5 ms). In a separate run I killed two workers with `kill -9` and all 200 tasks still finished.

[Code](https://github.com/abhinav29102005/ripple)

<br>

<a href="https://github.com/abhinav29102005/aegis"><img src="assets/aegis.svg" width="100%" alt="Aegis: spending limits for AI agents. A budget split into spent, held and available, above a chain of ledger entries: reserve, capture, settle."></a>

Checks an agent's payment against policy and holds the budget before any money moves, so parallel requests can't overspend. FastAPI and PostgreSQL, with a PayPal Orders v2 adapter and 350+ tests.

[Code](https://github.com/abhinav29102005/aegis)

<br>

<a href="https://github.com/abhinav29102005/tezz-lang"><img src="assets/tezz.svg" width="100%" alt="Tezz: a backend language you can write in Hinglish. rakho is let, agar is if, warna is else."></a>

A small language that compiles to JavaScript for Node.js and Cloudflare Workers. One short service definition generates the routing, CORS, body parsing and error handling. It's on npm, with a VS Code extension.

[Code](https://github.com/abhinav29102005/tezz-lang) · [Website](https://tezz.abhinavkumarsingh.tech) · [npm](https://www.npmjs.com/package/tezz-lang)

### More

- [UniCore](https://github.com/abhinav29102005/unicore): a campus platform built by a team of three. I did the Spring Boot backend, security and deployment. [Live](https://unicore.abhinavkumarsingh.tech)
- [LSSD Pipeline](https://github.com/abhinav29102005/lssd-pipeline): a job scheduler simulation with Raft leader election and a Three.js view of the cluster.
- [Nebula](https://github.com/abhinav29102005/nebula): a desktop voice assistant that starts looking up answers before you finish speaking.
- [GesturAI](https://github.com/abhinav29102005/ai_grp_est_2): a PyTorch model that recognises 18 activities from wearable sensor data (51 people, 3.4M records).
- [Lumo](https://github.com/abhinav29102005/eraser): a shared whiteboard with live cursors, built with the Microsoft Learn Student Chapter.

## Experience

**Software Engineering Intern, [COE-FS](https://coefs.thapar.edu), Thapar University** (Mar to Aug 2026)<br>
Cut median API response time by 40% with 100+ concurrent users by reworking PostgreSQL indexes and queries. Replaced manual SSH releases with Docker and GitHub Actions.

**Technical Secretary, Microsoft Learn Student Chapter, TIET** (Jul 2025 to now)<br>
Built the [hackathon app](https://play.google.com/store/apps/details?id=com.mlsc.makeathon7) that 100+ Makeathon teams used for submissions, judging and live leaderboards. Mentored 10+ junior developers.

**Technical Executive, URJA**<br>
Kept the event platform running for Thapar's national sports fest, with 10,000+ participants.

## Awards

- **Winner**, Agentic AI Hackathon 2025, Ulster University, UK ([certificate](https://abhinavkumarsingh.tech/cert_1.pdf))
- **Innovation Award**, Cyber AI Hackathon 2025, University of Derby, UK ([certificate](https://abhinavkumarsingh.tech/cert_2.pdf))
- **Special Mention**, Pitchcraft, IEEE Day 2025, GTB4CEC Delhi ([certificate](https://abhinavkumarsingh.tech/cert_3.pdf))
- **AWS Academy Graduate**, Cloud Foundations ([badge](https://www.credly.com/go/QqNYmw27))

## Tools I use

| Area | Tools |
|:--|:--|
| **Languages** | Python, TypeScript, JavaScript, Rust, Java, C++, C, SQL |
| **Backend** | FastAPI, Node.js, Spring Boot, WebSockets, MCP |
| **Data** | PostgreSQL, Redis, SQLite, MongoDB, FalkorDB |
| **Infrastructure** | Docker, Nginx, GitHub Actions, Linux, Cloudflare Workers, AWS, Azure |
| **Frontend** | React, Next.js, Tailwind CSS, Three.js |
| **Machine learning** | PyTorch, scikit-learn, ONNX |

<!--
  you opened raw view.
  most people don't do that.

  if you want to talk distributed systems, why Raft is both
  elegant and maddening, or just want to build something cool:

  asingh2910.official@gmail.com

  $ exit 0
-->

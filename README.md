<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <img src="assets/header-light.svg" width="100%" alt="Harsh Patel. I build backends that keep working when parts of them don't. Diagram: a worker fails, its message returns to the queue, and another worker delivers it." />
</picture>

Software engineer in Ahmedabad, working on **[TilliT](https://tillit.cloud)**, a cloud-native manufacturing platform, at Roima Intelligence. Factories don't pause for a failed deploy, so I care about what happens after the happy path: retries, duplicates, outages and recovery.

[Portfolio](https://harshpatel.is-a.dev/) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/harsh-patel-b85303256/) &nbsp;·&nbsp; [LeetCode](https://leetcode.com/u/Harsh_Patel_2601/) &nbsp;·&nbsp; [HackerRank](https://www.hackerrank.com/profile/Harsh_Patel_0265) &nbsp;·&nbsp; [harsh.work260@gmail.com](mailto:harsh.work260@gmail.com)

<br />

## Selected work

### [steadybeat](https://github.com/Harsh260105/steadybeat)

Health telemetry for a fleet of laptops. A small Go agent keeps measuring while the device is offline and catches up later, without storing anything twice.

`Go` `Python` `TimescaleDB` `React` `mTLS` `nginx`

<details>
<summary>How a measurement survives a crash, an outage and a lost reply</summary>
<br />

```mermaid
flowchart LR
  subgraph device
    C[collectors] --> B[batcher] --> Q[(queue on disk)] --> S[sender]
  end
  S -- "mutual TLS" --> G[gateway] --> I[ingest API]
  I -- "one transaction" --> T[(TimescaleDB)]
  I -. "acknowledged" .-> S
  S -. "only now removed" .-> Q
```

- Batches are checksummed and flushed to disk before they are sent. A crash costs at most the last minute.
- If a reply gets lost, the agent sends the batch again and the database recognises its ID.
- Each device creates its own private key, which never leaves it. Revoking a device locks it out.

</details>

### [tokenweir](https://github.com/Harsh260105/tokenweir)

One OpenAI-compatible endpoint in front of several LLM providers, with budgets, rate limits, failover and masking of personal data.

`Python` `FastAPI` `Redis` `Lua` `PostgreSQL` `OpenTelemetry` `Grafana`

<details>
<summary>How a request is paid for before it is sent</summary>
<br />

```mermaid
sequenceDiagram
  participant App
  participant Gateway
  participant Redis
  participant A as Provider A
  participant B as Provider B
  App->>Gateway: chat request
  Gateway->>Redis: reserve the most it can cost
  Redis-->>Gateway: within budget
  Gateway-xA: request fails
  Gateway->>B: same request
  B-->>Gateway: answer
  Gateway->>Redis: settle the real cost
  Gateway-->>App: answer
```

- The check and the reservation are one atomic Lua script, so parallel requests can't both spend the last cent.
- Streams can fail over too, until the first token has been sent.
- Personal data is masked before a provider sees it, and put back in the answer.

</details>

### Distributed job queue

Background jobs that don't get lost between the database and the broker, using a transactional outbox, idempotent consumers, and a dead-letter queue you can requeue by hand. A live dashboard shows every job.

`ASP.NET Core` `RabbitMQ` `MassTransit` `PostgreSQL` `SignalR` `React`

### Also

- **[Recruitment management](https://github.com/Harsh260105/Recruitment-Process-Management)**: hiring from application to offer, with role-based access and interview scheduling. `ASP.NET Core` `SQL Server` `React`
- **[FinWise](https://github.com/Harsh260105/FinWise)**: personal finance with budgets, receipt scanning and scheduled reports. `Next.js` `Supabase` `Prisma` `Inngest`

<br />

## Toolbox

| | |
| :-- | :-- |
| **Most days** | C#, TypeScript, SQL, ASP.NET Core, Node.js, React |
| **Also at home in** | Python, FastAPI, Go, Next.js, Spring Boot |
| **Data and messaging** | PostgreSQL, SQL Server, TimescaleDB, Redis, MongoDB, RabbitMQ |
| **Running it** | AWS, Docker, Podman, OpenTelemetry, Prometheus, Grafana |

**Certified:** AWS Solutions Architect Associate · Azure AI Fundamentals · IBM Node.js and MongoDB

**Studied:** B.Tech in Computer Engineering, CHARUSAT, 2022 to 2026, CGPA 9.13

<br />

<sub>The header is a hand-written SVG, <a href="assets/make_header.py">drawn by a short script</a>. No trackers, no stat cards.</sub>

# Game ideas: modern technology

Ideas for games built around today's technology: security, crypto, AI, networks and hardware. Each one fits in a single browser page, like Hashfarm Terminal.

---

## 1. Blue Team: Night Shift
**Genre:** real-time defence / puzzle · **Theme:** cybersecurity

You are the only security analyst on the night shift at a small company. Alerts stream in: failed logins, odd DNS lookups, a printer talking to a server in another country. Most are noise. Some are the start of a real attack.

- **Core loop:** read the logs, decide whether each alert is real, then contain it. You can block an IP, isolate a laptop, reset a password or wake up the boss.
- **Twist:** every action has a cost. Isolate the CEO's laptop by mistake and your trust meter drops. Ignore the real attack and ransomware spreads across the network map.
- **Progression:** unlock tools (a firewall, EDR, a honeypot, MFA rollout) and train junior analysts who handle easy alerts for you.
- **Why it's good:** teaches real concepts (phishing, lateral movement, least privilege) through play, not lectures.

## 2. Packet Courier
**Genre:** puzzle / logistics · **Theme:** networking

Build a network that gets packets from senders to receivers. Lay cables, place routers and switches, and set routing rules, while traffic grows and links fail.

- **Core loop:** each level has a traffic pattern and a budget. Packets that arrive late or get dropped cost points.
- **Twist:** later levels add encryption overhead, DDoS floods to filter and a rival who sabotages your links.
- **Look:** a clean animated map of glowing packets, satisfying to watch once it works.

## 3. Proof of Stake: Validator
**Genre:** strategy / risk management · **Theme:** crypto beyond mining

The follow-up to Hashfarm. Mining is over, and now you run validators. Lock up coins to validate blocks and earn rewards, but go offline or misbehave and part of your stake is "slashed".

- **Core loop:** balance uptime, spread risk across clients and regions, and choose which upgrades and votes to back.
- **Twist:** the chain holds governance votes. Each proposal changes the rules, and other players or bots can form coalitions.
- **Events:** network splits, buggy client releases, regulators knocking.

## 4. Zero Day Market
**Genre:** narrative choices / management · **Theme:** ethical hacking

You run a small security research lab. Each bug you find raises a dilemma: report it to the vendor for a bounty, publish it for fame, or sit on it while the vendor ignores you.

- **Core loop:** assign researchers to targets (routers, apps, smart fridges), find bugs and decide what to do with them.
- **Twist:** your choices shape reputation with three factions: vendors, the public and governments. Each opens different contracts and endings.
- **Why it's good:** shows that security is about people and choices, not just code.

## 5. Model Trainer
**Genre:** idle / tycoon · **Theme:** AI

Start with one GPU and a messy dataset. Train AI models, sell them to customers and scale up to a datacenter.

- **Core loop:** gather and clean data, pick a model size, train (power bills!) and evaluate it. Ship it if it's good enough.
- **Twist:** models can overfit, leak private data or "hallucinate" in front of a big client. Safety testing costs time but prevents disasters.
- **Hook from Hashfarm:** reuse the heat, power and hardware systems, and swap mining for training runs.

## 6. Phish Tank
**Genre:** quick-fire arcade · **Theme:** spotting scams

Emails, texts and pop-ups fly at you. Swipe left for scam, right for safe, against the clock.

- **Core loop:** short rounds that get harder: lookalike domains, fake invoices, deepfake voice messages, QR codes on parking meters.
- **Twist:** every mistake shows a short "here's the tell" card, so you get better as you play.
- **Why it's good:** a 2-minute game people actually learn from, and it's easy to share.

## 7. Root Access
**Genre:** terminal hacking puzzle · **Theme:** Linux and command line

A puzzle game played entirely in a fake terminal, like Hashfarm's hard mode. Each level is a small virtual machine with a goal, such as finding a hidden flag, fixing a broken server or tracing an intruder.

- **Core loop:** use real-style commands (`ls`, `cat`, `grep`, `chmod`, `ps`) in a safe, simulated system.
- **Twist:** levels get trickier: hidden files, misconfigured permissions, logs that lie.
- **Why it's good:** players pick up real command-line skills without breaking anything.

## 8. Grid Lock
**Genre:** city-builder / systems · **Theme:** smart cities and infrastructure security

Run the control room of a smart city. Balance power, water, traffic lights and data centres, while hackers probe your systems.

- **Core loop:** keep the city running and citizens happy, and upgrade old systems before they're exploited.
- **Twist:** connecting everything makes the city efficient but also opens more ways in. Every "smart" upgrade is a trade-off.

---

## Quick comparison

| Idea | Theme | Difficulty to build | Best for |
|---|---|---|---|
| Phish Tank | scams | easy | short sessions, sharing |
| Root Access | command line | medium | puzzle fans, learning |
| Packet Courier | networking | medium | builders |
| Blue Team: Night Shift | cybersecurity | medium | tense decisions |
| Model Trainer | AI | medium (reuses Hashfarm) | idle players |
| Proof of Stake: Validator | crypto | medium | strategy players |
| Zero Day Market | ethical hacking | medium | story lovers |
| Grid Lock | infrastructure | hard | city-builder fans |

**Suggested first pick:** *Blue Team: Night Shift* or *Phish Tank*. Both are fresh, fit in one page, and make cybersecurity fun to learn.

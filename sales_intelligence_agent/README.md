# Sales Intelligence Agent

A multi-agent AI pipeline that generates account sales battle cards in real-time, built with [Google ADK](https://google.github.io/adk-docs/) and Gemini 3.

**Give it a account + your product** → Get a complete battle card with positioning strategies, objection handling scripts, and visual comparisons.

## Features

- 🔍 **Live Research** - Real-time web search a target account 
- 📊 **Needs Analysis** - Deep dive into account data infrastructure requirements
- 👨🏻‍💼 **Competition Determination** - Research actual and potential competitors
- 🎯 **Positioning Intel** - Uncover how competitors position against NetApp
- ⚖️ **SWOT Analysis** - Honest strengths/weaknesses comparison of NetApp vs competition for this target account
- 💬 **Objection Scripts** - Ready-to-use responses for sales calls
- 📄 **Battle Card** - Professional HTML battle card for reps
- 📈 **Comparison Infographic** - AI-generated visual comparison (Gemini image)

## What It Does

Given an account and your product, the pipeline automatically:

1. **Researches the target account** - Company, funding, customers, reviews
2. **Analyzes target account infrastructure needs** - Storage, cloud, virtualization, AI, Security, Backup and DR, Observability, Open-Source Strategy, Other infastructure strageties
3. **Competition Determination** - Determine actual and potential competition
4. **Uncovers positioning** - Analyze NetApp's relative product positioning for a target account compared to any competitors
4. **Creates SWOT analysis** - Where NetApp win, where competitors win
5. **Generates objection scripts** - Top 10 objections with responses
6. **Builds battle card** - Professional HTML for sales reps
7. **Creates comparison chart** - Visual comparison

## Quick Start

### 1. Navigate to Project
```bash
cd gemini_agents/sales_intelligence_agent
python -m vene
```

### 2. Set Environment
```bash
echo 'GEMINI_API_KEY="YOUR_API_KEY"' > .env
```

### 3. Install & Run
```bash
.\Scripts\Activate
pip install -r requirements.txt
adk web
```

### 4. Try It
Open `http://localhost:8000` and try:
- *"Create a report to sell to Anthropic."*


## Example Prompts

| Our Product    | Target     | Prompt                                                       |
|----------------|------------|--------------------------------------------------------------|
| NetApp storage | Anthropic  | "Create a report for Anthropic."                             |


---

## Pipeline Architecture

```
User Query: "Create a report for Anthropic."
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│           SalesIntelligencePipeline (SequentialAgent)           │
│                                                                 │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│  │    Stage 1      │    │    Stage 2      │    │   Stage 3   │  │
│  │    Account      │───>│ Infrastructure  │───>│ Competition │  │
│  │   Research      │    │    Analysis     │    │  Analyzer   │  │
│  └─────────────────┘    └─────────────────┘    └─────────────┘  │
│           │                     │                     │         │
│           ▼                     ▼                     ▼         │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│  │    Stage 4      │    │    Stage 5      │    │   Stage 6   │  │
│  │    Position     │───>│     SWOT        │───>│ Objection   │  │
│  │    Analysis     │    │    Analysis     │    │  Generator  │  │
│  └─────────────────┘    └─────────────────┘    └─────────────┘  │
│                                                       │         │
│                                                       ▼         │
│                         ┌─────────────────┐    ┌─────────────┐  │
│                         │    Stage 7      │    │   Stage 8   │  │
│                         │  Battle Card    │───>│ Comparison  │  │
│                         │    Generator    │    │    Chart    │  │
│                         └─────────────────┘    └─────────────┘  │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
Artifacts: battle_card.html, comparison_chart.png
```

---

## Agent Details

### Stage 1: Account Research Agent

**Purpose:** Gathers comprehensive account intelligence through web search.

| Property   | Value                    |
|------------|--------------------------|
| Model      | `gemini-3-flash-preview` |
| Tools      | `google_search`          |
| Output Key | `account_profile`        |

**Researches:**
- Company overview (founded, HQ, size, funding)
- Target market and ideal customers
- Products and pricing tiers
- Recent news, launches, acquisitions
- Customer reviews (G2, Capterra, TrustRadius)

---

### Stage 2: Account Infrastructure Strategy Agent

**Purpose:** Deep analysis of account infrastructure capabilities and strategy.

| Property   | Value                    |
|------------|--------------------------|
| Model      | `gemini-3-flash-preview` |
| Tools      | `google_search`          |
| Output Key | `needs_analysis`         |

**Analyzes:**
- Storage Strategy
- Cloud Strategy
- Virtualization and containerization Strategy
- AI / Data / Analytics Strategy
- Security & Ransomware Resilience
- Backup & DR/Resilience
- Observability / Monitoring
- Open‑Source Strategy
- Other infrastructure strategies

---

### Stage 3: Competition Agent

**Purpose:** Researches competitors information using web search

| Property   | Value                    |
|------------|--------------------------|
| Model      | `gemini-3-flash-preview` |
| Tools      | `google_search`          |
| Output Key | `competition_analysis`   |

**Analyzes:**
- Company overview (founded, HQ, size, funding)
- Target market and ideal customers
- Products and pricing tiers
- Recent news, launches, acquisitions
- Customer reviews (G2, Capterra, TrustRadius)

---

### Stage 4: Positioning Analyzer Agent

**Purpose:** Uncovers account positioning and messaging strategy.

| Property   | Value                    |
|------------|--------------------------|
| Model      | `gemini-3-pro-preview`   |
| Tools      | `google_search`          |
| Output Key | `positioning_intel`      |

**Discovers:**
- Marketing messaging and taglines
- Target personas competition focus on
- How competition position against NetApp
- Analyst coverage (Gartner, Forrester, G2)
- Social proof and case studies

---

### Stage 5: SWOT Analysis Agent

**Purpose:** Creates honest strengths/weaknesses analysis.

| Property   | Value                    |
|------------|--------------------------|
| Model      | `gemini-3-pro-preview`   |
| Tools      | None (synthesis)         |
| Output Key | `swot_analysis`          |

**Produces:**
- Top 5 NetApp strengths for account (with evidence)
- Top 5 NetApp weaknesses for account
- Where YOU win against them
- Competitive landmines to set in deals

---

### Stage 6: Objection Handler Agent

**Purpose:** Creates scripts for handling acount objections.

| Property   | Value                    |
|------------|--------------------------|
| Model      | `gemini-3-pro-preview`   |
| Tools      | None (synthesis)         |
| Output Key | `objection_scripts`      |

**Creates:**
- Top 10 objections with scripted responses
- Proof points for each response
- Killer questions to ask prospects
- Trap-setting phrases for early in deals

---

### Stage 7: Summary HTML Agent

**Purpose:** Generates professional HTML summary page.

| Property   | Value                       |
|------------|-----------------------------|
| Model      | `gemini-3-flash-preview`    |
| Tools      | `generate_summary_html` |
| Output Key | `battle_card_result`        |

**Battle Card Includes:**
- Quick stats header
- At-a-glance comparison (We Win / They Win / Toss-up)
- Feature comparison table
- Objection handling cheat sheet
- Killer questions
- Landmines to set

**Artifact:** `battle_card_TIMESTAMP.html`

---

### Stage 8: Battle Card Image Agent

**Purpose:** Creates visual comparison infographic using Gemini image generation.

| Property   | Value                                                      |
|------------|------------------------------------------------------------|
| Model      | `gemini-3-flash-preview`                                   |
| Tools      | `generate_battle_card_image` (uses `gemini-2.0-flash-exp`) |
| Output Key | `chart_result`                                             |

**Infographic Features:**
- AI-generated professional comparison graphic
- Side-by-side feature comparison visualization
- Color-coded scores (green = you, red = account)
- Key differentiators highlighted
- Overall verdict badge

**Artifact:** `battle_card_TIMESTAMP.png`

---

## Project Structure

```
sales_intelligence_agent/
├── __init__.py        # Exports root_agent
├── agent.py           # All 8 agents + pipeline
├── tools.py           # Battle card HTML + comparison chart tools
├── outputs/           # Generated artifacts saved here
└── README.md          # This file
```

## Generated Artifacts

All artifacts are saved to the **Artifacts tab** in ADK web and the **`outputs/`** folder:

```
outputs/
├── battle_card_20260104_143052.html           # Full battle card document
└── comparison_infographic_20260104_143105.png # AI-generated comparison visual
```

| Artifact               | Format  | Description                                   |
|------------------------|---------|-----------------------------------------------|
| Battle Card            | HTML    | Sales-ready competitive battle card           |
| Comparison Infographic | PNG/JPG | AI-generated visual comparison (Gemini image) |

---

## Battle Card Sections

The generated HTML battle card includes:

1. **Header** - Account name, last updated date
2. **Quick Stats** - 5-6 one-liner facts
3. **At a Glance** - Three columns: We Win | They Win | Toss-up
4. **Feature Comparison** - Table with checkmarks
5. **Their Strengths** - Red indicators (be honest!)
6. **Their Weaknesses** - Green indicators (opportunities)
7. **Objection Handling** - Top 5 with quick responses
8. **Killer Questions** - Questions to ask prospects
9. **Landmines** - Traps to set in account deals

---

## ADK Features Used

| Feature                 | Usage                                            |
|-------------------------|--------------------------------------------------|
| **SequentialAgent**     | 8-stage pipeline orchestration                   |
| **google_search**       | Real-time account research                       |
| **Custom Tools**        | HTML battle card, AI-generated infographics      |
| **Image Generation**    | Gemini image model for comparison visuals        |
| **Artifacts**           | Saving battle cards per session                  |
| **State Management**    | Passing research between stages via `output_key` |
| **Coordinator Pattern** | Root agent routes to pipeline                    |

## Models Used

| Agent                 | Model                        | Why                |
|-----------------------|------------------------------|--------------------|
| AccountResearch       | `gemini-3-flash-preview`     | Fast web search    |
| Infrastructure        | `gemini-3-flash-preview`     | Fast web search    |
| Competition           | `gemini-3-flash-preview`     | Fast web search    |
| PositioningAnalyzer   | `gemini-3-pro-preview`       | Strategic analysis |
| SWOT                  | `gemini-3-pro-preview`       | Deep synthesis     |
| ObjectionHandler      | `gemini-3-pro-preview`       | Script quality     |
| BattleCardGenerator   | `gemini-3-flash-preview`     | HTML generation    |
| ComparisonChart Agent | `gemini-3-flash-preview`     | Orchestration      |
| Comparison Tool       | `gemini-3-pro-image-preview` | Image generation   |

---

## References

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Multi-Agent Patterns in ADK](https://developers.googleblog.com/developers-guide-to-multi-agent-patterns-in-adk/)
- [Gemini API](https://ai.google.dev/gemini-api/docs)

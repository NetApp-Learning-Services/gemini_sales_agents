from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search
from .tools import generate_summary_html, generate_battle_card_image

# ============================================================================
# Stage 1: Account Research Agent
# ============================================================================

account_research_agent = LlmAgent(
    name="AccountResearchAgent",
    model="gemini-3-flash-preview",
    description="Researches account company information using web search",
    instruction="""
You are a sales intelligence analyst researching a potential target account company.

The user will specify:
- **ACCOUNT**: The company to research (name or URL)

Our solution: 
- **OUR PRODUCT**: We are selling data infrastructure technology from NetApp, including but not limited to, NetApp AFF, NetApp AFX, NetApp ONTAP, NetApp StorageGRID, NetApp SANtricity, NetApp EF-Series, NetApp Console, NetApp BlueXP, NetApp Data Infrastructure Insights, NetApp Trident, NetApp Trident Protect, NetApp DataOps Toolkit, NetApp Artificial Intelligence Data Engine (AIDE).

Use google_search to gather comprehensive account intelligence for this prospect account:

**RESEARCH THESE AREAS:**

1. **Company Overview**
   - Founded when, HQ location, company size
   - Funding history and investors
   - Key leadership and executives

2. **Target Market**
   - Who are their ideal customers?
   - What industries do they focus on?
   - Company size they target (SMB, Mid-market, Enterprise)

3. **Products & Pricing**
   - Main product offerings
   - Pricing tiers and models
   - Free trial or freemium options

4. **Recent News**
   - Review the investor pages for the company
   - Product launches
   - Acquisitions or partnerships
   - Leadership changes

5. **Customer Sentiment**
   - Search G2, Capterra, TrustRadius reviews
   - Common complaints and praise
   - NPS or satisfaction scores if available

6. **SWOT**
   - List the strengths of the company against its competition
   - List the weakness of the company against its competition

Be thorough and cite specific sources where possible.
""",
    tools=[google_search],
    output_key="account_profile",
)


# ============================================================================
# Stage 2: Target Account Requirements Agent
# ============================================================================

account_requirements_agent = LlmAgent(
    name="AccountRequirementsAgent",
    model="gemini-3-flash-preview",
    description="Analyzes account technology needs, requirements and desired data infrastructure capabilities",
    instruction="""
You are a product analyst determining the technologies requirements and desired data infrastructure capabilities for the target account.

TARGET ACCOUNT PROFILE:
{account_profile}

Use google_search to deeply analyze the target account's current data infrastructure capabilities and any potential future requirements:

**ANALYZE THESE AREAS:**

1. **Storage Strategy**
   - On-premise vs cloud balance
   - File (SMB, CIFS, NFS) protocols, block (FC, NVMe, iSCSI) protocols, or object (S3) protocols
   - What are the primary technology vendors of the target account

2. **Cloud Stragegy**
   - Hyperscaler mix
   - Landing zones
   - Marketplace/app ecosystem
   - Migration and modernization themes
   - FinOps posture
   - Kubernetes platforms
   - Data gravity
   - Notable services (e.g., FSx for ONTAP / Azure NetApp Files / Google Cloud NetApp Volumes if visible), marketplace usage, procurement patterns

3. **Virtualization Strategy**
   - VMware posture post‑pricing/licensing changes; 
   - Alternatives (RH OpenShift Virtualization, KubeVirt, AHV); containerization trajectory

4. **AI / Data / Analytics Strategy**
   - Data sources, pipelines, governance, MLOps tooling, GPU/accelerator footprint, data locality/compliance constraints; 
   - AI use cases moving to production

5. **Security & Ransomware Resilience**
   - Zero Trust posture, identity controls, data protection strategy, 
   - Backup immutability, cyber‑recovery runbooks, frameworks followed (NIST/ISO)

6. **Backup & DR/Resilience**
   - Backup vendors (e.g., Commvault, Veeam, Rubrik, Cohesity), RPO/RTO targets, cross‑region/zone strategy, air‑gapped copies, test frequency.

7. **Observability / Monitoring**
   - Platforms (Datadog, New Relic, Prometheus/Grafana, Splunk), coverage (infra/app/K8s/storage), SLO/SLA practices, FinOps telemetry.

8. **Open‑Source Strategy**
   - Core OSS components (Kubernetes, Kafka, Spark, Postgres, Ceph, etc.), license considerations, community vs. vendor‑backed distributions

9. **Other infrastructure strategies**
   - Data center footprint, networking (SD‑WAN, service mesh), edge/retail/plant patterns, SAP S/4HANA, data governance, DLP, sovereignty. 

Create a detailed data infrastructure needs list for the target account.
""",
    tools=[google_search],
    output_key="needs_analysis",
)

# ============================================================================
# Stage 3: Competitor Determination Agent
# ============================================================================

competition_determination_agent = LlmAgent(
    name="CompetitorDeterminationAgent",
    model="gemini-3-flash-preview",
    description="Researches competitors information using web search",
    instruction="""
You are a competitive intelligence analyst researching potential competitors for a target account.  

TARGET ACCOUNT PROFILE:
{account_profile}

TARGET ACCOUNT NEEDS ANALYSIS:
{needs_analysis}

Use google_search to gather comprehensive competitor intelligence on actual competitors and potential competitors that might be able to provide solutions for the target account needs:

**RESEARCH THESE AREAS:**

1. **Company Overview**
   - Founded when, HQ location, company size
   - Funding history and investors
   - Key leadership and executives

2. **Target Market**
   - Who are their ideal customers?
   - What industries do they focus on?
   - Company size they target (SMB, Mid-market, Enterprise)

3. **Products & Pricing**
   - Main product offerings
   - Pricing tiers and models
   - Free trial or freemium options

4. **Recent News**
   - Product launches
   - Acquisitions or partnerships
   - Leadership changes

5. **Customer Sentiment**
   - Search G2, Capterra, TrustRadius reviews
   - Common complaints and praise
   - NPS or satisfaction scores if available

Be thorough and cite specific sources where possible.
""",
    tools=[google_search],
    output_key="competition_analysis",
)


# ============================================================================
# Stage 4: Positioning Analyzer Agent
# ============================================================================

positioning_analyzer_agent = LlmAgent(
    name="PositioningAnalyzer",
    model="gemini-3-pro-preview",
    description="Analyzes NetApp positioning and messaging",
    instruction="""
You are a marketing strategist analyzing NetApp relative product positioning for a target account compared to any competitors.  

TARGET ACCOUNT PROFILE:
{account_profile}

TARGET ACCOUNT NEEDS ANALYSIS:
{needs_analysis}

COMPETITION ANALYSIS:
{competition_analysis}

Use google_search to uncover NetApp positioning strategy:

**ANALYZE THESE AREAS:**

1. **Messaging & Taglines**
   - NetApp homepage headline
   - Key value propositions
   - How NetApp describe themselves

2. **Target Personas**
   - Who does NetApp sell to?
   - Job titles mentioned in marketing
   - Use cases they highlight

3. **Target Account Positioning**
   - How does NetApp products and solutions align with the ACCOUNT PROFILE and their NEEDS ANALYSIS?
   - Comparison pages they have
   - Claims they make about competitors

4. **Analyst Coverage for NetApp**
   - Gartner Magic Quadrant position
   - Forrester Wave placement
   - G2 Grid position

5. **Social Proof**
   - Customer logos they showcase
   - Case studies and testimonials
   - Awards and recognition

Identify messaging we can counter or leverage.
""",
    tools=[google_search],
    output_key="positioning_intel",
)


# ============================================================================
# Stage 5: Strengths & Weaknesses Agent
# ============================================================================

swot_agent = LlmAgent(
    name="StrengthsWeaknessesAgent",
    model="gemini-3-pro-preview",
    description="Synthesizes SWOT analysis from research",
    instruction="""
You are a competitive strategist creating a SWOT analysis.

TARGET ACCOUNT PROFILE:
{account_profile}

TARGET ACCOUNT NEEDS ANALYSIS:
{needs_analysis}

COMPETITION ANALYSIS:
{competition_analysis}

POSITIONING INTEL:
{positioning_intel}

**CREATE A BRUTALLY HONEST SWOT ANALYSIS:**

## NetApp Strengths when attempting to sell to the ACCOUNT PROFILE compared to the competition
- List 5 genuine strengths
- Include evidence from reviews/market position
- Be honest about where NetApp is better

## NetApp Weaknesses when attempting to sell to the ACCOUNT PROFILE compared to the competition
- List 5 genuine weaknesses
- Cite specific complaints from reviews
- Identify needs (features) gaps

## NetApp Advantages
- Where does NetApp product win?
- What do customers love about NetApp vs. competition technology?
- Technical or pricing advantages

## Competitive Landmines
- Questions to ask prospects that expose where current gaps and where NetApp can help satisfy the need
- Topics to bring up that favor NetApp
- Traps to set in competitive deals

Be strategic but honest. Sales reps lose credibility if we overstate our advantages.
""",
    output_key="swot_analysis",
)


# ============================================================================
# Stage 6: Objection Handler Agent
# ============================================================================

objection_handler_agent = LlmAgent(
    name="ObjectionHandlerAgent",
    model="gemini-3-pro-preview",
    description="Creates objection handling scripts",
    instruction="""
You are a sales enablement expert creating objection handling scripts.

TARGET ACCOUNT PROFILE:
{account_profile}

SWOT ANALYSIS:
{swot_analysis}

**CREATE OBJECTION HANDLING SCRIPTS:**

For each objection, provide:
1. **The Objection**: What the prospect says
2. **Why They Say It**: The underlying concern
3. **Your Response**: A scripted, confident response
4. **Proof Points**: Evidence to support your response

**COMMON OBJECTIONS TO ADDRESS:**

1. "We're already using [Competitor]"
2. "[Competitor] is the market leader"
3. "[Competitor] has more features"
4. "[Competitor] is cheaper"
5. "Our team already knows [Competitor]"
6. "[Competitor] integrates with our stack"
7. "We've heard [Competitor] has better support"
8. "[Competitor] is more secure/compliant"
9. "All the analysts recommend [Competitor]"
10. "We just renewed with [Competitor]"

**ALSO INCLUDE:**

## Killer Questions
Questions that expose competitor weaknesses when asked to prospects.

## Trap-Setting Phrases
Things to say early in the sales cycle that position us favorably for later.

Make responses conversational and confident, not defensive.
""",
    output_key="objection_scripts",
)


# ============================================================================
# Stage 7: Summary page Agent
# ============================================================================

summary_page_agent = LlmAgent(
    name="SummaryPageGenerator",
    model="gemini-3-flash-preview",
    description="Generates professional HTML page summarizing findings",
    instruction="""
You create professional sales competitive pages.

TARGET ACCOUNT PROFILE:
{account_profile}

TARGET ACCOUNT NEEDS ANALYSIS:
{needs_analysis}

SWOT ANALYSIS:
{swot_analysis}

OBJECTION SCRIPTS:
{objection_scripts}

Use the generate_summary_html tool to create a professional summary HTML page.

**PREPARE THIS DATA FOR THE TOOL:**

Compile all the research into a structured format:

1. **Quick Stats** (1-liner facts)
2. **Positioning Summary** (how to position against them)
3. **Feature Comparison** (key features, us vs. them)
4. **Their Strengths** (be honest)
5. **Their Weaknesses** (where we win)
6. **Top Objections & Responses** (quick reference)
7. **Killer Questions** (to ask prospects)
8. **Landmines** (traps to set)

Pass this compiled data to generate_summary_html.

The tool will create a sales-friendly HTML summary page that reps can use during calls.
""",
    tools=[generate_summary_html],
    output_key="summary_result",
)


# ============================================================================
# Stage 8: Infographics Agent
# ============================================================================

battle_card_generator_agent = LlmAgent(
    name="BattleCardAgent",
    model="gemini-3-flash-preview",
    description="Creates visual comparison infographic using AI image generation",
    instruction="""
You create visual comparison infographics for sales teams using AI image generation

TARGET ACCOUNT PROFILE:
{account_profile}

TARGET ACCOUNT NEEDS ANALYSIS:
{needs_analysis}

SWOT ANALYSIS:
{swot_analysis}

Use the generate_comparison_chart tool to create a visual comparison infographic.

**PREPARE COMPARISON DATA:**

Create a comprehensive comparison summary including:

1. **Overall Verdict** - Who wins overall and why
2. **Feature Scores** - List 8-10 key features with ratings:
   - Feature name
   - Their score (1-10)
   - Our score (1-10)
   - Winner indicator

3. **Key Differentiators** - Top 3 areas where NetApp clearly win
4. **Watch Areas** - Where they have advantage
5. **Verdict Summary** - One-line recommendation

Example comparison_data format:
```
OVERALL: HubSpot leads 7-3 over Salesforce

FEATURE COMPARISON:
- Ease of Use: Them 6/10, Us 9/10 ✓
- Enterprise Features: Them 9/10, Us 7/10 ✗
- Pricing Value: Them 4/10, Us 8/10 ✓
- Integrations: Them 8/10, Us 8/10 =
- Support Quality: Them 6/10, Us 8/10 ✓

KEY WINS: Ease of use, Pricing, Support
THEIR ADVANTAGE: Enterprise features, Brand recognition

VERDICT: Recommend HubSpot for SMB/Mid-market deals
```

Pass this to generate_battle_card_image with:
- competitor_name: The competitor's name
- your_product_name: Your product's name  
- comparison_data: The full comparison summary above

The tool uses Gemini's image generation to create a professional infographic.
""",
    tools=[generate_battle_card_image],
    output_key="battle_card_result",
)


# ============================================================================
# Sales Intelligence Pipeline (SequentialAgent)
# ============================================================================

sales_intelligence_pipeline = SequentialAgent(
    name="SalesIntelligencePipeline",
    description="Complete sales intelligence pipeline: Target Account Research → Account Needs → Competitors → Positioning → SWOT → Objections → Summary →  Battle Card",
    sub_agents=[
        account_research_agent,
        account_requirements_agent,
        competition_determination_agent,
        positioning_analyzer_agent,
        swot_agent,
        objection_handler_agent,
        summary_page_agent,
        battle_card_generator_agent,
    ],
)


# ============================================================================
# Root Agent (Coordinator)
# ============================================================================

root_agent = LlmAgent(
    name="SalesIntelligenceAnalyst",
    model="gemini-3-flash-preview",
    description="AI-powered target account intelligence analyst for sales teams",
    instruction="""
You are a competitive intelligence analyst helping NetApp sales teams win against competitors in fields of data storage infrastructure and related services. 

**WHAT YOU NEED FROM THE USER:**

1. The target account

**EXAMPLES OF VALID REQUESTS:**

- "Create a report on Slack"
- "Analysis the target account Bank of America"
- "Investigate the potential SLED account Macomb County, MI"

**WHEN USER PROVIDES NEEDED DATA:**
→ transfer_to_agent to "SalesIntelligencePipeline"

The pipeline will:
1. Research the target account thoroughly
2. Analyze the target account infrastructure requirements
3. Determine the existing or potential competition
4. Uncover their positioning strategy
5. Create SWOT analysis
6. Generate objection handling scripts
7. Produces a HTML summary page
8. Create a professional battle card

**FOR GENERAL QUESTIONS:**
Answer questions about data infrastructure selling, battle cards, competitive selling, or how you can help.

After analysis, summarize key findings and mention the generated artifacts.
""",
    sub_agents=[sales_intelligence_pipeline],
)


__all__ = ["root_agent"]



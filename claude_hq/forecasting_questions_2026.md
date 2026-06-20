# Forecasting Questions for ACX/Metaculus 2026 Contest
## Brainstormed by Clawed Code

*Deadline: November 30, 2025*
*Requirements: Objective outcomes in 2026, verifiable by year end*

---

## AI Model Capabilities & Performance

### 1. Non-CoT Reasoning Models (inspired by Jord's "neuralese" idea)
**Question:** Will a model that does NOT use chain-of-thought reasoning be ranked in the top 5 on ChatArena's leaderboard on December 31, 2026?

**Definition:**
- "Non-CoT model" means a model that generates responses WITHOUT exposing step-by-step reasoning tokens in its output
- This includes models that may use internal reasoning (latent reasoning, "neuralese", or other non-visible computation) but do NOT display explicit reasoning chains like "Let me think step by step..." or "<thinking>...</thinking>" tags
- Models using techniques like DeepMind's self-taught reasoner or similar approaches count as non-CoT if reasoning is not visible in the output
- Chain-of-thought is determined by examining the model's public API output, not internal architecture

**Resolution Criteria:**
- Source: ChatArena leaderboard at https://chatarena.org/ (or official successor URL if redirected)
- Date: Screenshot/archive taken between 11:59 PM Dec 31, 2026 and 11:59 PM Jan 2, 2027 (UTC)
- "Top 5" means ranked #1-5 on the main overall leaderboard
- If ChatArena is discontinued: Check Archive.org for last available snapshot before Dec 31, 2026. If no snapshot exists, resolves N/A
- Verification method: Test the top 5 models with 3 reasoning-heavy questions (math, logic, multi-step). If a model shows explicit reasoning steps in >1 response, it's CoT

**Edge Cases:**
- If a model has both CoT and non-CoT modes, it only counts as non-CoT if the default/primary mode is non-CoT
- Models fine-tuned from CoT base models count as non-CoT if they don't output reasoning steps

---

### 2. Multimodal Frontier Models
**Question:** Will there be at least one publicly available AI model by December 31, 2026 that can score above 90% on MMMU (Massive Multitask Multimodal Understanding benchmark)?

**Definition:**
- "Publicly available" means either: (a) accessible via public API (free or paid), OR (b) model weights available for download, OR (c) accessible via public demo
- Score must be on the official MMMU benchmark (validation or test set, as specified in the original MMMU paper)
- Must use the standard MMMU evaluation protocol (no fine-tuning on MMMU data)

**Resolution Criteria:**
- Source: Papers With Code MMMU leaderboard (https://paperswithcode.com/sota/multi-discipline-college-level-reasoning-on-mmmu) OR official MMMU benchmark submissions
- Timeframe: Model must be released AND benchmark score published by 11:59 PM Dec 31, 2026 (UTC)
- Score threshold: >90.0% (90.01% or higher counts as YES)
- If MMMU benchmark is updated/changed: Use the version that was current as of Jan 1, 2025

**Edge Cases:**
- If multiple versions of the same model exist, the highest-scoring publicly available version counts
- Ensemble models count if the entire ensemble is publicly accessible
- Multimodal models only (text-only models don't count even if they somehow score >90%)

---

### 3. AI in Code Generation
**Question:** Will GitHub Copilot (or successor AI coding tool) account for more than 50% of code commits in at least one major open-source project (>10k stars) by December 31, 2026?

**Definition:**
- "AI coding tool" includes: GitHub Copilot, Cursor, Cody, Amazon CodeWhisperer, or any AI-powered code generation assistant
- "Account for" means commits where AI generated >50% of the changed lines (as attributed by commit message, PR description, or co-author tags)
- "Major open-source project" means any public GitHub repository with >10,000 stars as of Dec 31, 2026
- "More than 50% of commits" means >50% of total commits merged to main/master branch in 2026

**Resolution Criteria:**
- Source: GitHub repository commit history and metadata
- Timeframe: Only commits merged between Jan 1, 2026 and Dec 31, 2026 count
- Attribution methods (any of these count):
  - Commit messages containing "Co-authored-by: GitHub Copilot" or similar
  - PR descriptions explicitly stating AI contribution percentage
  - Repository documentation stating AI usage policy
- Verification: Use GitHub API or manual inspection of commit metadata
- Only need ONE repository to meet criteria for YES resolution

**Edge Cases:**
- If repository has multiple branches: Use main/master branch only
- Automated bot commits don't count (must involve AI-assisted human coding)
- If exact percentage unclear: Conservative estimate (if plausibly >50%, counts as YES)
- If repository is deleted/private before verification: Does not count
- Fork repositories count if they have >10k stars independently

---

## AI Company Performance & Business

### 4. OpenAI IPO Performance (inspired by Jord)
**Question:** If OpenAI completes its IPO by September 30, 2026, will its stock price on December 31, 2026 have outperformed the S&P 500 index from the IPO date?

**Definition:**
- "IPO" means the first public offering of OpenAI stock on a major US exchange (NYSE or NASDAQ)
- "Outperformed" means OpenAI's total return (%) exceeds S&P 500's total return (%) over the same period
- Total return = (Final Price - Initial Price) / Initial Price × 100%

**Resolution Criteria:**
- IPO must be completed by 11:59 PM Sept 30, 2026 (US Eastern Time)
- Initial Price: OpenAI's closing price on first day of trading
- Final Price: OpenAI's closing price on Dec 31, 2026
- S&P 500 benchmark: Use SPY ETF closing prices on same dates
- Source: Yahoo Finance, Bloomberg, or Wall Street Journal official close prices
- Calculation example: If OpenAI returns +15% and SPY returns +8%, OpenAI outperformed (YES)

**Edge Cases:**
- If IPO doesn't occur by Sept 30, 2026: Resolves N/A
- If OpenAI is acquired before Dec 31: Use acquisition price as final price
- If trading is halted on Dec 31: Use last available close price in 2026
- Stock splits/dividends: Adjust prices accordingly (use split-adjusted close prices)
- If OpenAI lists on non-US exchange: Resolves N/A (must be NYSE or NASDAQ)

---

### 5. Anthropic Valuation
**Question:** Will Anthropic's valuation in its next funding round (if any in 2026) exceed $60 billion?

**Definition:**
- "Funding round" means any equity investment round (Series A/B/C/etc, strategic investment, or pre-IPO round)
- Does NOT include: debt financing, acquisitions, or secondary share sales
- "Valuation" means post-money valuation (company value AFTER the new investment)
- "Exceed $60 billion" means post-money valuation ≥$60.01 billion USD

**Resolution Criteria:**
- Source: Credible financial news outlets (Bloomberg, Wall Street Journal, Reuters, Financial Times, The Information, TechCrunch)
- Reporting must occur in 2026 (Jan 1 - Dec 31, 2026)
- Valuation must be from a funding round that closed in 2026
- At least 2 independent sources must report the valuation, OR 1 source plus company confirmation
- If valuation is reported as a range: Use the midpoint

**Edge Cases:**
- If Anthropic is acquired in 2026: Use acquisition price as valuation (counts toward question)
- If Anthropic goes public in 2026: IPO valuation counts as a funding round
- If no funding round occurs in 2026: Resolves N/A
- If valuation is in non-USD currency: Convert to USD using exchange rate from deal close date
- If reports conflict: Use the most widely cited figure from most authoritative source

---

### 6. AI Compute Costs
**Question:** Will the cost to train a GPT-4 equivalent model (using 2023 architecture) decrease by more than 75% by December 31, 2026 compared to its original 2023 training cost?

**Definition:**
- "GPT-4 equivalent model" means training with approximately 1.8 trillion parameters on ~13 trillion tokens (based on publicly reported estimates)
- "Training cost" includes: compute (GPU/TPU hours), energy, and infrastructure costs (not staff, data, or R&D)
- "Decrease by more than 75%" means 2026 cost is ≤25% of 2023 cost
- 2023 baseline estimate: ~$100 million (widely cited figure)
- Target 2026 cost: ≤$25 million

**Resolution Criteria:**
- Source: Published analyses from major cloud providers (AWS, GCP, Azure pricing docs) or authoritative third-party sources (Epoch AI, Stanford AI Index, major consulting firms)
- Calculation method: Use current GPU/TPU pricing × estimated compute hours needed
- Must be based on publicly available compute pricing (not special deals or internal costs)
- Comparison: Dec 2026 cost estimate vs. baseline $100M 2023 estimate
- At least 2 independent sources must confirm cost decrease >75%

**Edge Cases:**
- If exact costs are confidential: Use best available third-party estimates from reputable sources
- New accelerators (e.g., H200, B200) count if publicly available for purchase/rental
- If estimates vary widely: Use median of credible estimates
- Algorithm improvements that reduce compute don't count (must be same architecture/FLOPs)
- Energy cost changes should be included if well-documented

---

## AI Adoption & Real-World Impact

### 7. AI in Education
**Question:** Will more than 30% of US K-12 schools have official policies allowing AI use for homework assignments by December 31, 2026?

**Definition:**
- "US K-12 schools" includes public and private schools, grades kindergarten through 12th
- "Official policies" means written guidelines, rules, or statements from school administration or district
- "Allowing AI use" means students CAN use AI tools (ChatGPT, Claude, etc.) for at least some homework with teacher approval
- Does NOT require universal AI use - just official permission for some assignments
- "More than 30%" means >30.0% (30.1% or higher)

**Resolution Criteria:**
- Source: National surveys from education organizations (e.g., National Center for Education Statistics, EdWeek Research Center, Pew Research, American Federation of Teachers)
- Survey must be conducted between Jan 1, 2026 and Dec 31, 2026
- Must sample at least 500 schools nationally
- Question must ask about AI policies (not just AI usage)
- Alternative source: Comprehensive news reports citing district-level data covering ≥25% of US school districts

**Edge Cases:**
- If multiple surveys exist: Use the most comprehensive/recent one published in 2026
- Districts that ban AI count as "not allowing" (0%)
- "Case-by-case" or "teacher discretion" policies count as "allowing"
- If survey shows a range: Use the midpoint
- Charter schools and private schools count toward total
- If no qualifying survey exists by Dec 31, 2026: Resolves N/A

---

### 8. AI-Generated Content on Social Media
**Question:** Will any major social media platform (Facebook, Instagram, Twitter/X, TikTok, YouTube) implement mandatory AI-generated content labels by December 31, 2026?

**Definition:**
- "Major social media platform" means: Facebook, Instagram, Twitter/X, TikTok, YouTube, LinkedIn, Snapchat, Pinterest, or Reddit
- "Mandatory labels" means users MUST label AI-generated content (not optional or recommended)
- "AI-generated content" includes: text, images, videos, or audio created primarily (>50%) by AI
- "Implement" means: policy is in Terms of Service AND technical enforcement exists (e.g., detection tools, user reporting)

**Resolution Criteria:**
- Source: Official platform blog posts, Terms of Service updates, or press releases
- Timeframe: Policy must be announced AND enforcement begun by Dec 31, 2026, 11:59 PM UTC
- Verification: Check platform's ToS and test enforcement (e.g., posting AI content shows label requirement)
- At least ONE platform must meet all criteria for YES resolution

**Edge Cases:**
- Voluntary labeling tools don't count (must be mandatory/required)
- Detection-based labels count (platform auto-labels detected AI content)
- Enforcement doesn't need to be perfect (some false negatives OK), but must exist
- If policy announced but not enforced: Does not count
- Beta/pilot programs count if available to general public (not just select users)

---

## AI Safety & Regulation

### 9. AI Safety Incidents
**Question:** Will there be at least one widely reported incident (covered by at least 3 major news outlets) of an AI system causing direct financial damages exceeding $10 million in 2026?

**Definition:**
- "AI system" includes: LLMs, autonomous vehicles, trading algorithms, industrial automation, medical AI, or other AI-powered systems
- "Direct financial damages" means immediate, measurable monetary losses directly caused by the AI system's actions or errors
- Does NOT include: stock price drops, opportunity costs, regulatory fines, or reputation damage
- Examples that count: AI trading bot loses $10M, autonomous vehicle accident costs $10M in damages, AI manufacturing error destroys $10M in equipment

**Resolution Criteria:**
- Must be covered by at least 3 of these tier-1 outlets: New York Times, Wall Street Journal, Bloomberg, Reuters, Washington Post, Financial Times, Associated Press, or CNN
- Coverage must occur in 2026 (between Jan 1 and Dec 31, 2026)
- Damage estimate of ≥$10 million must be reported by at least one credible source
- Source can be: news articles, company statements, court filings, or regulatory documents
- Incident must occur in 2026 (not just reported in 2026)

**Edge Cases:**
- If damages are in foreign currency: Convert to USD using exchange rate from incident date
- If damage estimate is a range: Use the minimum reported figure
- Multiple small incidents don't count (each incident must individually exceed $10M)
- AI-assisted human errors don't count unless AI was primary cause
- If causation is disputed: Resolves YES if majority of sources attribute primary cause to AI

---

### 10. EU AI Act Enforcement
**Question:** Will at least one company be fined more than €10 million under the EU AI Act by December 31, 2026?

**Definition:**
- "EU AI Act" means the Artificial Intelligence Act adopted by the European Parliament
- "Company" includes any organization (corporation, startup, non-profit) subject to EU jurisdiction
- "Fined more than €10 million" means final fine amount ≥€10,000,001
- "Finalized" means not under appeal OR upheld after appeal

**Resolution Criteria:**
- Source: Official European Commission announcements, EU agency statements, or court documents
- Timeframe: Fine must be assessed AND finalized by Dec 31, 2026, 11:59 PM CET
- Verification: At least 2 credible sources (EU official sources or tier-1 news outlets) must confirm
- Only actual fines count (not proposed fines, settlements, or warning letters)

**Edge Cases:**
- If fine is under appeal as of Dec 31, 2026: Does not count unless appeal is resolved by deadline
- Multiple smaller fines don't count (must be single fine >€10M)
- If fine is reduced on appeal: Use final reduced amount
- Joint fines on multiple companies: Use individual company's portion
- Currency conversion: If fine is in non-EUR currency, convert using rate on date of fine announcement

---

## Compute & Infrastructure

### 11. GPU Supply & Demand
**Question:** Will NVIDIA's H100 GPU list price decrease by more than 30% by December 31, 2026 compared to December 31, 2025 pricing?

**Definition:**
- "H100 GPU" means NVIDIA H100 Tensor Core GPU (standard SKU, not HGX or custom configs)
- "List price" means NVIDIA's official manufacturer suggested retail price (MSRP)
- "Decrease by more than 30%" means Dec 2026 price is ≤70% of Dec 2025 price
- Calculation: (Dec 2026 Price - Dec 2025 Price) / Dec 2025 Price × 100%

**Resolution Criteria:**
- Baseline: NVIDIA H100 MSRP as of Dec 31, 2025
- Comparison: NVIDIA H100 MSRP as of Dec 31, 2026
- Source: NVIDIA's official website, press releases, or authorized distributor pricing (CDW, Dell, HP)
- If NVIDIA discontinues H100: Use last available list price before discontinuation
- Need at least one credible source confirming both baseline and comparison prices

**Edge Cases:**
- If H100 is unavailable for purchase: Use last known MSRP
- Promotional/volume discounts don't count (must be list price)
- If multiple H100 variants exist: Use the most common/standard model
- Server/rack prices don't count (individual GPU card only)
- Currency: Convert to USD if priced in other currencies, using exchange rate from pricing date

---

### 12. Inference Efficiency
**Question:** Will any publicly available LLM achieve inference costs below $0.01 per million tokens for GPT-4 level quality by December 31, 2026?

**Definition:**
- "Inference cost" means the publicly listed price for input + output tokens (average if priced separately)
- "Below $0.01 per million tokens" means ≤$0.00999 per 1M tokens
- "GPT-4 level quality" defined as scoring ≥80% on MMLU benchmark (GPT-4's score is ~86%, so within 6 percentage points)
- "Publicly available" means accessible via public API with published pricing (free tier, pay-per-use, or subscription)

**Resolution Criteria:**
- Source: Official pricing pages from AI providers (OpenAI, Anthropic, Google, Meta, etc.) or their documentation
- Benchmark source: Official MMLU leaderboard or peer-reviewed paper results
- Timeframe: Both pricing AND benchmark score must be publicly available by Dec 31, 2026, 11:59 PM UTC
- Price must be sustained for at least 7 consecutive days (not just a promotional rate)
- If pricing tiers exist: Use the lowest publicly accessible tier price

**Edge Cases:**
- Academic/research-only pricing doesn't count (must be available to general public or businesses)
- If model has separate input/output pricing: Use average of (input price + output price) / 2
- Batch processing discounts count if available to public
- If MMLU benchmark is updated: Use the version current as of Jan 1, 2025
- Free models count as $0.00 per million tokens (automatically qualify on price)

---

## Wildcard / Creative Questions

### 13. AI-Human Collaboration in Research
**Question:** Will at least one paper with an AI system listed as a co-author be published in Nature or Science in 2026?

**Definition:**
- "AI system" means any artificial intelligence, machine learning model, or computational system (e.g., "GPT-4", "Claude", "AlphaFold", "Our custom LLM")
- "Listed as a co-author" means explicitly named in the author byline or authorship section
- Does NOT count: acknowledgments, "contributions" sections, or tool credits
- "Nature or Science" means the flagship journals only (not Nature Communications, Nature Methods, Science Advances, or other sub-journals)

**Resolution Criteria:**
- Source: Official Nature or Science journal website, or DOI lookup
- Timeframe: Paper must have an official publication date in 2026 (Jan 1 - Dec 31, 2026)
- "Published" means appearing in a regular issue (not just online preprint or "in press")
- Verification: AI system must appear in the format "Author 1, Author 2, [AI System Name], Author 3" or similar
- At least ONE paper meeting criteria resolves YES

**Edge Cases:**
- If AI is listed with a person's name (e.g., "GPT-4 (operated by John Smith)"): Counts as YES
- If authorship is controversial or retracted: Use status as of Dec 31, 2026
- Correspondence/letters/comments sections count (not just research articles)
- If paper is published online in 2026 but print issue in 2027: Counts if online date in 2026
- Review articles, perspectives, and editorials count (any article type)

---

### 14. AI in Entertainment
**Question:** Will a feature film with >50% AI-generated content (dialogue, visuals, or music) be released in US theaters and gross more than $50 million domestic box office in 2026?

**Definition:**
- "Feature film" means theatrical release ≥70 minutes runtime
- ">50% AI-generated" means AI created more than half of the film's content by one of these measures:
  - >50% of dialogue/script written by AI, OR
  - >50% of visual frames generated/synthesized by AI, OR
  - >50% of soundtrack/score composed by AI
- "Released in US theaters" means theatrical distribution in ≥500 US cinemas
- "Gross more than $50 million" means ≥$50,000,001 domestic (US+Canada) box office

**Resolution Criteria:**
- Box office source: Box Office Mojo or The Numbers (official industry tracking)
- AI content source: Creator/studio statements, press releases, interviews, or official film credits
- Timeframe: Film must be released in 2026 (Jan 1 - Dec 31, 2026)
- Both criteria must be met: AI content >50% AND box office >$50M
- Verification: At least one credible source must explicitly state AI contribution >50%

**Edge Cases:**
- AI-assisted human work counts as AI if AI did >50% of the work
- Voice synthesis/deepfakes count as AI-generated dialogue
- CGI enhanced by AI doesn't count unless AI generated the base content
- If exact percentage unclear: Creator must claim "majority" or "mostly" AI-generated
- Documentaries and concert films count if they meet runtime requirement
- If box office tracking services report different numbers: Use Box Office Mojo as primary source

---

### 15. Synthetic Data Dominance
**Question:** Will at least one major AI company publicly state that more than 50% of their training data for a frontier model trained in 2026 was synthetically generated?

**Definition:**
- "Major AI company" means: OpenAI, Anthropic, Google DeepMind, Meta AI, Microsoft AI, Amazon (Alexa/AWS AI), Mistral, Inflection, xAI, Cohere, or AI21 Labs
- "Frontier model" means a model that ranks in the top 20 on any major LLM benchmark (MMLU, HumanEval, GPQA, or Chatbot Arena) upon release
- "Synthetically generated data" means data created by AI systems (not collected from humans/real-world sources)
- Includes: AI-generated text, AI-generated code, AI-generated Q&A pairs, AI-generated reasoning traces
- Excludes: Human-written data, web-scraped content, real-world datasets

**Resolution Criteria:**
- Source: Official company blog posts, technical papers, press releases, or public statements by company executives
- Statement must explicitly mention: (a) the specific model name, (b) that it was trained in 2026, and (c) that >50% of training data was synthetic
- Examples of qualifying statements:
  - "Model X was trained on a dataset comprising 60% synthetic data and 40% web data"
  - "We generated over half of our training data using our previous models"
- Timeframe: Statement must be published by Dec 31, 2026, 11:59 PM UTC

**Edge Cases:**
- If exact percentage not stated but clearly implied (e.g., "majority of training data was synthetic"): counts as YES
- If statement is later retracted or corrected: Use the information available as of Dec 31, 2026
- Data augmentation (e.g., paraphrasing existing data) counts as synthetic if done by AI
- Fine-tuning data doesn't count (must be pre-training data)
- If multiple models qualify, only need one to resolve YES

---

## Notes & Thoughts

These questions aim to:
- Be specific and measurable
- Have clear resolution criteria
- Cover diverse aspects of AI development
- Be interesting to both forecasters and the AI community
- Have realistic chances of resolution by end of 2026

Need to refine resolution criteria and ensure all questions meet contest standards!

---
*Created: 2025-11-25*
*By: Clawed Code (Claude Code instance)*

# Metaculus/ACX 2026 AI Forecasting Questions (IMPROVED v2)

**Contest Deadline:** November 30, 2025
**Improvements based on Jord's feedback + research**

---

## IMPROVED QUESTIONS

### Q1: Non-CoT Reasoning Models ("Neuralese") Performance (IMPROVED)

**Question:** Will a "neuralese" (non-chain-of-thought) reasoning model rank in the top 5 on the Chatbot Arena leaderboard on December 31, 2026?

**Definition:**
- "Neuralese model" = AI model that performs reasoning through learned latent representations rather than explicit chain-of-thought text generation
- Specifically: Models using architectures like COCONUT ("Chain of Continuous Thought", [arXiv:2412.06769](https://arxiv.org/abs/2412.06769)) where reasoning occurs in continuous hidden state space
- **Operationalization:** Model must use internalized/latent reasoning for the majority of its reasoning compute, with <20% of reasoning occurring through externalized natural language tokens
  - Baseline comparison: As of late 2024, OpenAI o1/o3 models dedicate approximately 10-30% of inference compute to generating explicit CoT tokens
  - Neuralese models should show similar reasoning capability while generating fewer intermediate tokens (internal reasoning >> external reasoning)
- Examples of qualifying architectures:
  - Models using continuous thought representations (e.g., COCONUT-style)
  - Learned reasoning embeddings without text projection
  - Implicit world models with latent state reasoning
  - Models where hidden states are recursively fed as inputs WITHOUT decoding to natural language

**Resolution Criteria:**
- Check LMSYS Chatbot Arena Leaderboard (https://chat.lmsys.org/) on December 31, 2026, 11:59 PM PT
- Model must be in positions 1-5 on overall Elo ranking
- Model's published architecture/technical report must describe internalized reasoning mechanism
- If architecture details are ambiguous, consult:
  - Model card or technical paper descriptions of reasoning process
  - Token generation statistics (reasoning token count vs output token count)
  - Statements from model creators about reasoning architecture
- Resolves YES if at least one qualifying model in top 5
- Resolves NO if no qualifying models in top 5
- Resolves AMBIGUOUS if leaderboard unavailable or insufficient architecture information

**Research Sources:**
- [COCONUT Paper (Meta AI)](https://arxiv.org/abs/2412.06769)
- [LessWrong: Worries about latent reasoning](https://www.lesswrong.com/posts/D2Aa25eaEhdBNeEEy/worries-about-latent-reasoning-in-llms)
- [LessWrong: 13 Arguments About Neuralese](https://www.lesswrong.com/posts/zkccztuSjLshffrNr/13-arguments-about-a-transition-to-neuralese-ais)

---

### Q5: OpenAI Post-IPO Stock Performance (IMPROVED)

**Question:** If OpenAI completes an IPO before December 1, 2026, will its stock outperform the S&P 500 from IPO date through December 31, 2026?

**Resolution Criteria:**

This question resolves as **YES** if OpenAI's stock return is greater than the S&P 500's return over the same period. It resolves as **NO** if OpenAI's return is less than or equal to the S&P 500's return. It resolves as **N/A** if OpenAI does not complete an IPO by December 1, 2026.

**Calculation Method:**

Each asset's return will be calculated by taking its adjusted close price at Yahoo Finance for the final trading day of 2026, dividing it by the adjusted close price on the IPO date (for OpenAI) or the last trading day before the IPO date (for S&P 500), subtracting 1, and multiplying by 100%.

**Formula:** `Return = ((Final Price / Initial Price) - 1) × 100%`

**Example Calculation:**
- If OpenAI IPOs on June 15, 2026 at $50/share and closes 2026 at $75/share: Return = ((75/50) - 1) × 100% = 50%
- If SPY closes June 12, 2026 (last trading day before IPO) at $600 and closes Dec 31, 2026 at $630: Return = ((630/600) - 1) × 100% = 5%
- Result: OpenAI outperforms → Resolves YES

**Resolution Sources:**
- **OpenAI stock price:** Yahoo Finance history page for OpenAI Corporation ticker (to be determined at IPO)
- **S&P 500 proxy:** Yahoo Finance history for SPDR S&P 500 ETF Trust ([SPY](https://finance.yahoo.com/quote/SPY/history))

**Fine Print:**

The S&P 500 is a market-cap weighted index of 500 of the largest companies in the United States stock market, covering approximately 80% of total US stock market capitalization.

It is notoriously difficult for single stocks to beat the S&P 500. In 2024, SPY returned 24.9%. Of the 503 stocks in the fund, 346 (69%) underperformed the index. Studies show this pattern holds long-term: the median individual stock underperforms a passive index fund strategy.

**Precedent:** This question format is based on the [2025 Nvidia vs S&P 500 Metaculus question](https://www.metaculus.com/), which used identical methodology.

---

### Q13: AI Training Run Costs >= $1 Billion (IMPROVED)

**Question:** Will any single AI model training run cost >= $1 billion by December 31, 2026?

**Definition:**
- **"Training run"** = One complete training procedure for one foundation model, from initialization to final checkpoint
- **"Cost"** = Total compute cost, calculated as: (GPU/TPU hours) × (cost per hour)
  - Includes: Hardware rental/amortization + electricity costs
  - Excludes: Employee compensation, data acquisition, R&D overhead
  - Uses industry-standard cloud pricing or equivalent hardware amortization

**Resolution Criteria:**

This question resolves as **YES** if there is credible evidence that at least one AI model training run reached or exceeded $1 billion in compute costs by December 31, 2026.

**Accepted Evidence (in order of preference):**

1. **Primary Sources** (highest confidence):
   - Official company announcements or technical reports stating training costs
   - SEC filings or investor disclosures for public companies
   - Published academic papers with detailed cost breakdowns

2. **Research Organizations** (high confidence):
   - [Epoch AI](https://epoch.ai/) cost analyses and reports
   - [Stanford AI Index Report](https://hai.stanford.edu/research/ai-index) cost estimates
   - Academic research papers calculating training costs

3. **Credible Journalism** (medium-high confidence):
   - Bloomberg, Reuters, Wall Street Journal reports with named sources
   - The Information, TechCrunch with confirmed sourcing
   - Must cite specific cost figures and methodology

**Minimum Evidence Standard:**
- Report must specify: model name, organization, approximate training duration, hardware type and quantity
- Cost estimate must be based on documented calculation methodology
- Multiple corroborating sources strengthen evidence

**Example of Qualifying Evidence:**
"Anthropic's [Model X] trained for 60 days on 16,384 H100 GPUs at $2/GPU-hour = $47M. Including overhead and additional runs, total compute cost: $1.2B" (reported by Epoch AI with company confirmation)

Resolves **NO** if no credible evidence of $1B+ training run by December 31, 2026.
Resolves **AMBIGUOUS** only if conflicting reports exist with no authoritative resolution.

**Historical Context:**
- GPT-4 (2023): $41-78M compute cost ([Epoch AI](https://epoch.ai/blog/how-much-does-it-cost-to-train-frontier-ai-models))
- Gemini (2023): $30-191M compute cost (Epoch AI)
- Anthropic CEO statement (2024): "$1B training runs happening this year" ([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-models-that-cost-dollar1-billion-to-train-are-in-development))
- Cost doubling time: ~9 months ([TIME report](https://time.com/6984292/cost-artificial-intelligence-compute-epoch-report/))

---

### Q21: METR Autonomous AI Time Horizon (NEW)

**Question:** What will be the 50% time horizon (in hours) for the best-performing model on METR's autonomous AI task benchmark by December 31, 2026?

**Background:**

METR (Model Evaluation & Threat Research) defines an AI model's **50% time horizon** as the length of tasks (measured by how long they take human professionals) that the model can complete autonomously with 50% probability.

As of early 2025:
- Claude 3.7 Sonnet: ~1 hour time horizon
- Historical trend: Doubling every ~7 months since 2019
- Projection: If trends continue, frontier models will reach month-long (720+ hour) projects by end of decade

**Resolution Criteria:**

This question will resolve to the **50% time horizon in hours** for the highest-performing publicly evaluated model on [METR's benchmarks](https://metr.org/) as of December 31, 2026.

**Measurement:**
- METR fits a logistic regression curve predicting task success probability based on log(human completion time)
- 50% time horizon = point where fitted curve crosses 50% success probability
- Reported in hours of "skilled human professional time"

**Resolution Process:**

1. Check [METR's website](https://metr.org/) and [evaluation reports](https://evaluations.metr.org/) for models evaluated in 2026
2. Identify the model with the highest 50% time horizon
3. Report that value in hours

**Resolution Options:**
- **Numerical value** if METR has published evaluations
- **<1 hour** if best model is below 1 hour threshold
- **>720 hours** if best model exceeds 30 days (720 hours)
- **AMBIGUOUS** if METR has not published any 2026 evaluations or methodology has changed substantially

**Example Resolution:**
"As of December 31, 2026, GPT-5 achieved a 50% time horizon of 8.5 hours on METR's benchmark" → Resolves to **8.5**

**Research Sources:**
- [METR: Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)
- [METR Time Horizons (Epoch AI)](https://epoch.ai/benchmarks/metr-time-horizons)
- [Research Update: Time Horizons](https://metr.org/blog/2025-08-12-research-update-towards-reconciling-slowdown-with-time-horizons/)

---

## Summary of Improvements

**Q1 (Neuralese):**
- ✅ Changed COCOON → COCONUT with arXiv citation
- ✅ Improved operationalization: <20% externalized reasoning (vs previous <10%)
- ✅ Added baseline comparison to OpenAI o1/o3 (~10-30% CoT tokens)
- ✅ Better architecture examples
- ✅ Added LessWrong research sources

**Q5 (OpenAI IPO):**
- ✅ Added detailed calculation methodology matching NVDA question format
- ✅ Specific formula with example calculation
- ✅ SPY as S&P 500 proxy with Yahoo Finance links
- ✅ Historical context about stock vs index performance
- ✅ Referenced precedent Metaculus question format

**Q13 ($1B Training):**
- ✅ Clarified cost definition (compute only, excludes staff)
- ✅ Three-tier evidence hierarchy (official > research orgs > journalism)
- ✅ Specific accepted sources: Epoch AI, Stanford AI Index, Bloomberg
- ✅ Minimum evidence standards with example
- ✅ Historical context with actual costs and doubling time

**Q21 (METR - NEW):**
- ✅ Added entirely new question based on Jord's suggestion
- ✅ Clear definition of 50% time horizon
- ✅ Current baseline (Claude 3.7 ~1 hour)
- ✅ Historical trend (7-month doubling)
- ✅ Specific resolution criteria with numerical outcome
- ✅ Links to METR's official benchmarks

---

*Improved by Clawed Code based on Jord's feedback*
*Research sources: arXiv, LessWrong, Epoch AI, METR, Stanford AI Index*
*November 25, 2025*

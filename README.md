# Job Application Writing Skills & ES Agent Suite

This project packages **Agent Skills** (`skills/`) and a **three-role ES Subagent Suite** (`.claude/agents/`) for Japanese and English job-application writing, compatible with Codex and Claude Code.

## Included Agents (`.claude/agents/`)

For high-stakes ES submissions, separate research, drafting, and adversarial review across least-privilege subagents:

```text
[es-researcher] (read-only)  -->  Company & Culture Fit Brief
        |
        v
[es-writer]     (edit/lint)  -->  ES Draft + Lint Decision Ledger
        |
        v
[es-reviewer]   (read-only)  -->  PASS/REVISE Verdict + 面接深掘り質問
```

- `es-researcher`: Read-only company & culture researcher. Checks prior same-company ES, verifies official primary sources (`中期経営計画`, IR, products, JDs, official interviews), isolates review-site insights as unquoted pain-point hypotheses, and outputs a structured **Company & Culture Fit Brief**.
- `es-writer`: ES drafter and naturalness editor. Runs `Design Brief → Draft → Lint (natural-japanese + es_lint.py) → Decision Ledger → Two-Pass Self-Audit` under strict factual fidelity and company-centered tailoring.
- `es-reviewer`: Read-only adversarial Japanese HR recruiter and hiring manager. Audits drafts on 5 axes (5-second scan, Competitor-Swap Test, company-centering & granularity, factual integrity, naturalness/false-positive discipline) and generates 3–5 sharp `面接深掘り質問`.

## Included Skills (`skills/`)

- `company`: Company, role, prompt, and fit research for science and engineering applicants targeting technical, R&D, manufacturing, IT, data, AI, simulation, or technical-sales work.
- `japanese-es-writing`: Japanese Entry Sheet writing for Japanese companies and foreign/global companies in Japan, combining ES anti-pattern guards, company-centered tailoring, an ES-specific lint layer, and the vendored Natural Japanese inspection, diagnosis, readability, and style-profile core.
- `nature-polishing`: English polishing, restructuring, and Chinese-to-English rewriting support.
- `nature-writing`: English structure drafting from claims, notes, and rough source material.

The main ES skill is designed for Chinese-speaking applicants who need help with:

- 志望動機
- 自己PR
- ガクチカ / 学生時代に力を入れたこと
- 研究概要
- 面接想定問答
- Chinese notes to natural Japanese ES prose
- Company-specific rewriting for Japanese companies and foreign companies
- Semiconductor devices, manufacturing, equipment, materials, inspection/test, packaging, EDA/TCAD, simulation, and manufacturing-AI applications
- English application writing and polishing for foreign companies
- Word-count reduction and polishing
- User-authorized web page fetching for company research

## Install

Windows PowerShell:

```powershell
# Codex skills (default)
.\install.ps1

# Claude Code skills + 3-role ES agents (~/.claude/skills and ~/.claude/agents)
.\install.ps1 -Target claude

# Both Codex and Claude Code
.\install.ps1 -Target all
```

macOS or Linux:

```bash
# Codex skills (default)
bash install.sh

# Claude Code skills + 3-role ES agents
bash install.sh --claude

# Both Codex and Claude Code
bash install.sh --all
```

In Claude Code, opening this repository directly also auto-discovers `.claude/agents/es-{researcher,writer,reviewer}.md` at project scope.

Manual install:

Copy the needed directories under `skills/` into your Codex (`$CODEX_HOME/skills/`) or Claude (`~/.claude/skills/`) skills directory, and optionally copy `.claude/agents/*.md` into `~/.claude/agents/`:

```text
~/.codex/skills/company
~/.codex/skills/japanese-es-writing
~/.codex/skills/nature-polishing
~/.codex/skills/nature-writing
```

## Use

After installation, start a new Codex session. You can either name a skill explicitly or describe the task naturally. Naming the skill is useful when you want precise routing.

The integrated Natural Japanese core uses [`uv`](https://docs.astral.sh/uv/) to load SudachiPy and its dictionary from the upstream scripts' inline dependency metadata. The ordinary ES-specific lint has no third-party Python dependency. Experimental semantic analysis is opt-in because its first run downloads a substantially larger model stack.

## Which Skill To Use

| Task | Use this skill | Typical request |
|---|---|---|
| Science/engineering company and role research | `company` | `用 company 对比三家材料企业的研究开发职，并分析我的研究经历属于直接还是相邻匹配。` |
| Technical ES strategy before Japanese drafting | `company` + `japanese-es-writing` | `先用 company 整理技术岗位匹配，再用 japanese-es-writing 写成400字日语志望動機。` |
| Japanese ES for Japanese companies | `japanese-es-writing` | `用 japanese-es-writing 帮我写三菱商事的志望動機，400字以内。` |
| Japanese ES for foreign/global companies in Japan | `japanese-es-writing` | `用 japanese-es-writing 帮我针对 Google Japan 的 software engineer 岗位改一版日语自己PR。` |
| Chinese notes to natural Japanese ES | `japanese-es-writing` | `把这段中文经历改成日语ガクチカ，300字以内，语气适合日本就活。` |
| Semiconductor company or technical role | `japanese-es-writing` | `根据我的薄膜工艺和仿真研究经历，写一版面向半导体设备公司的研究概要和志望動機。` |
| English application draft from notes | `nature-writing` | `用 nature-writing 根据这些中文要点写一版英文 cover letter。` |
| English ES / motivation statement structure | `nature-writing` | `用 nature-writing 帮我组织外企申请的英文 Why this company answer，200 words。` |
| Polish existing English application text | `nature-polishing` | `用 nature-polishing 润色这段英文 personal statement，让它更自然、更职业。` |
| Chinese draft to polished English | `nature-polishing` | `把这段中文申请理由改成英文，不要直译，适合外企申请。` |

## Recommended Workflows

### Science and Engineering Company Research

1. Use `company` to identify the exact technical role, work object, company distinction, and whether the applicant has direct, adjacent, or developmental fit.
2. Use `japanese-es-writing` only when converting that strategy into a finished Japanese ES or checking naturalness.

Example:

```text
先用 company 分析东京电子的工艺工程师岗位和我的表面反应研究如何连接，再用 japanese-es-writing 写成400字日语志望動機。
```

### Japanese ES

1. Use `japanese-es-writing` for the draft.
2. Provide company name, role, word or character limit, your experience, and the strength you want to show.
3. Ask for a stricter version if the first draft is too generic or too long.

Drafts follow default rules learned from professional ES tutor revisions plus company-centered culture-match tailoring: 「、」 instead of 「・」 in lists, full names for material and reaction abbreviations, the research purpose in the first sentence, past tense for finished experiences, 「私は」 at most once per answer, varied closing verbs across one company's answers, subtraction to 1–2 company-aligned selling points, BU/process-anchored 志望動機 with verified role pain points and collaborative closings, ES-specific anti-pattern Before/After guards, and structured interview Q&A frameworks. The rules are in `references/es/revision-rules.md`, `references/es/openings-and-endings.md`, `references/es/anti-patterns.md`, `references/es/frameworks.md`, and `references/company/tailoring.md`; `es_lint.py` flags most lintable issues for review.

Invocation syntax (supported in skills that accept arguments):

```text
/japanese-es-writing [write|revise|tailor|score|interview] [quick|full|exp] [prompt, file, or notes]
/company [map|compare|fit|prompt|strategy|research] [company, role, or notes]
```

Example:

```text
用 japanese-es-writing 帮我把这段中文经历改成 400 字以内的日语ガクチカ。
```

For semiconductor applications, also provide the target value-chain segment or company, recruiting role, research method, the phenomenon you studied, and one concrete result. The skill distinguishes device, manufacturing, equipment, materials, inspection/test, packaging, EDA/TCAD, simulation, and manufacturing-AI narratives instead of treating semiconductor work as one category.

### English Application Writing

Use `nature-writing` when you only have notes or Chinese material and need a new English answer.

```text
用 nature-writing 根据下面的中文经历写一版 250 words 的英文 motivation statement，目标是外企材料研发岗位。
```

Use `nature-polishing` when you already have an English draft and need revision.

```text
用 nature-polishing 润色下面这段英文 cover letter，保持真实经历，不要夸大。
```

### Japanese And English Versions

When you need both languages, draft the content logic once, then adapt by language:

1. Use `japanese-es-writing` for the Japanese ES version.
2. Use `nature-writing` to build the English version from the same facts.
3. Use `nature-polishing` for final English tone and concision.

Example:

```text
先用 japanese-es-writing 帮我写日语自己PR，再用 nature-writing 基于同一经历写英文版，最后用 nature-polishing 压到 180 words。
```

## Information To Provide

For better results, include:

- Target company and role
- Language: Japanese or English
- Output type: 志望動機, 自己PR, ガクチカ, cover letter, motivation statement, personal statement, career goals
- Word or character limit
- Your real experience, actions, result, and reflection
- What strength you want to emphasize
- Company research notes or job description, if available

## Project Structure

```text
.claude/
  agents/
    es-researcher.md
    es-writer.md
    es-reviewer.md
.agents/
  onecareer-es-research.md
es-research/
  onecareer/
    README.md
    browser_control.py
    onecareer_browser_fetch.py
    onecareer_es_digest.py
skills/
  company/
    SKILL.md
    agents/openai.yaml
    references/
      index.md
      company-index.md
      corpus-findings.md
      role-playbooks.md
      industry-tailoring.md
      source-method.md
  japanese-es-writing/
    SKILL.md
    agents/openai.yaml
    THIRD_PARTY_NOTICES.md
    scripts/
      quality/
        es_lint.py
      research/
        auth_fetch.py
        config.example.json
    references/
      es/
        anti-patterns.md
        revision-rules.md
        openings-and-endings.md
        frameworks.md
        japanese-style.md
        output-patterns.md
      company/
      workflows/
      semiconductor/
        index.md
        industry-map.md
        roles-and-fit.md
        terminology-ja-zh.md
        es-playbook.md
        source-notes/
    vendor/
      natural-japanese/
        SKILL.md
        LICENSE
        assets/
        references/
        scripts/
  nature-polishing/
    SKILL.md
    references/
  nature-writing/
    SKILL.md
    agents/
    references/
tools/
  docx/
    README.md
    build_furigana_docx.py
    convert_markdown_to_docx.ps1
    requirements.txt
    vendor/
scripts/
  validate_repo.py
tests/
  test_es_lint.py
```

## Verification

Run the zero-dependency repository validator and `es_lint.py` unit tests after editing skills, agents, or lint rules:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## Integrated Natural Japanese Core

`skills/japanese-es-writing/vendor/natural-japanese/` is an unmodified snapshot of [`coji/natural-japanese`](https://github.com/coji/natural-japanese) at the commit recorded in `UPSTREAM_COMMIT`. It retains the upstream skill instructions, writing constitution, diagnostic scoring, forbidden-pattern and translationese catalogs, readability references, style-profile template, lint/outline/terms/semantic/calibration scripts, and regression fixtures.

The parent `japanese-es-writing` skill supplies the ES-specific routing and priority rules. In normal operation it combines the upstream morphology-aware lint with `scripts/quality/es_lint.py`; full and scoring modes progressively load the additional upstream tools and references. Semiconductor knowledge is routed through `references/semiconductor/index.md`, while the large author-provided source notes remain available without being loaded by default. Licensing and provenance are recorded in `skills/japanese-es-writing/THIRD_PARTY_NOTICES.md`.

## Optional Web Fetching

The skill includes `skills/japanese-es-writing/scripts/research/auth_fetch.py` for fetching pages that the user is authorized to access. Users must configure their own account credentials through environment variables.

For OneCareer ES and company-fit research, use the independent research module instead of putting browser collection inside a skill:

```powershell
python .\es-research\onecareer\onecareer_browser_fetch.py --companies .\es-research\onecareer\onecareer_companies.example.txt --out fetched\onecareer --allow-any-domain
```

The helper opens a browser, lets you log in with your own OneCareer account, then iterates through a company list. For each company, it can collect ES/体験談, OneCareer company pages, career-plan/career-path pages, and values/求める人物像 pages. Open the exact page in the browser and press Enter in the terminal to save the page text.

Browser control is separated into:

```text
es-research/onecareer/browser_control.py
```

Adjust Playwright launch settings, profile handling, viewport, timeouts, and page text extraction there. Keep OneCareer-specific company-list and saving logic in:

```text
es-research/onecareer/onecareer_browser_fetch.py
```

After saving pages, create a digest for improving the Japanese ES writing references:

```powershell
python .\es-research\onecareer\onecareer_es_digest.py --input fetched\onecareer --out fetched\onecareer_digest.md
```

Use the digest to learn common ES prompts and writing patterns. Do not copy OneCareer candidate answers verbatim into drafts or skill references.

The default research targets are `es,company,career,values`. To narrow the run:

```powershell
python .\es-research\onecareer\onecareer_browser_fetch.py --companies .\es-research\onecareer\onecareer_companies.example.txt --out fetched\onecareer --targets es,career,values --allow-any-domain
```

Install Playwright first if needed:

```powershell
python -m pip install playwright
python -m playwright install chromium
```

Company list format:

```text
Sony Group
KDDI
Hitachi Systems,https://www.onecareer.jp/companies
```

The agent-facing copy of this workflow is in:

```text
.agents/onecareer-es-research.md
```

Copy and edit the example config:

```text
skills/japanese-es-writing/scripts/research/config.example.json
```

Credentials must be set locally, not committed to GitHub.

Windows PowerShell:

```powershell
$env:EXAMPLE_USERNAME="your-email@example.com"
$env:EXAMPLE_PASSWORD="your-password"
$env:EXAMPLE_SESSION_COOKIE="name=value"
```

macOS or Linux:

```bash
export EXAMPLE_USERNAME="your-email@example.com"
export EXAMPLE_PASSWORD="your-password"
export EXAMPLE_SESSION_COOKIE="name=value"
```

Run:

```bash
python skills/japanese-es-writing/scripts/research/auth_fetch.py --config skills/japanese-es-writing/scripts/research/config.example.json --site example --url https://example.com/page --out fetched/example
```

Use this only for pages the user is allowed to access. The script does not bypass CAPTCHA, paywalls, access controls, or rate limits.

# Semiconductor Roles and Evidence Mapping

Use this reference to map an applicant's actual experience to the problem a semiconductor employer needs solved. Match evidence before writing an industry claim.

## 1. Role Families

| Segment | Typical role | What the work must accomplish | Evidence that can support fit |
|---|---|---|---|
| Device/fab | プロセス開発 | establish a stable recipe and control variation | DOE, thin films, plasma, wet chemistry, statistics, process data |
| Device/fab | プロセスインテグレーション | connect multiple unit processes to device/yield targets | cross-process reasoning, root-cause analysis, coordination |
| Device/fab | デバイス開発 | translate structure/material/interface into electrical behavior | device physics, TCAD, electrical measurement, reliability |
| Manufacturing | 歩留まり改善／欠陥解析 | find failure mechanisms and reduce loss | wafer maps, image/data analysis, hypothesis testing, failure analysis |
| Equipment | 装置開発 | make equipment physically stable, precise, clean, and maintainable | mechanical, thermal, fluid, vacuum, plasma, optics, controls |
| Equipment | プロセス開発／アプリケーション | demonstrate customer process performance on equipment | process knowledge, experiment–model comparison, customer communication |
| Equipment | フィールドサービス | restore and sustain tool performance at customer sites | troubleshooting, safety, documentation, cross-cultural coordination |
| Materials | 材料研究開発 | connect composition and structure to process performance | synthesis, formulation, spectroscopy, surface/interface analysis |
| Materials | 生産技術／品質保証 | transfer a material to stable, traceable mass production | scale-up, SPC, contamination, lot consistency, corrective action |
| Inspection/metrology | アルゴリズム／アプリケーション | detect and interpret defects with sufficient sensitivity and throughput | optics/e-beam, image processing, ML, signal analysis, process context |
| Test | テスト開発／アプリケーション | improve coverage, time, contact, and diagnosis | circuits, measurement, automation, statistics, failure analysis |
| Packaging | プロセス／材料／信頼性 | integrate interconnect, heat, stress, and material interfaces | bonding, polymers, thermal/mechanical analysis, reliability tests |
| EDA/TCAD | ソフトウェア／R&D／アプリケーション | improve model accuracy, algorithm performance, or design flow | numerical methods, device models, C++/Python, Linux, HPC, user support |
| Factory/data | 製造データ分析／自動化 | turn equipment and process data into decisions | anomaly detection, virtual metrology, predictive maintenance, databases |

Job titles differ by company. Verify the recruiting page and use its terminology.

## 2. Simulation Is Different by Employer Type

### Lithography systems

Typical domains: optical imaging, diffraction, resist behavior, OPC/ILT/SMO, overlay, thermal deformation, vibration, motion control, contamination, and computational optimization.

Relevant evidence: optics/electromagnetics, numerical optimization, HPC/GPU, control, model calibration, image/pattern data.

### Process equipment

Typical domains: chamber flow, heat transfer, plasma, surface reactions, film growth, etch profiles, wet cleaning, coating/development, particles, and process windows.

Relevant evidence: CFD/FEM, reaction–transport models, DFT/MD/KMC, thin films, spectroscopy, process experiments, statistical modeling.

### EDA/TCAD and chip-to-system simulation

Typical domains: process/device simulation, circuit/timing/power analysis, signal and power integrity, electromagnetics, thermal/mechanical analysis, packaging, and workflow integration.

Relevant evidence: semiconductor devices, numerical algorithms, C++/Python/Tcl, Linux, software engineering, CAE/EDA automation, reproducible pipelines.

Never claim direct fit from merely knowing a software name. Show which physical question was modeled, how parameters were calibrated, what evidence was compared, and what decision improved.

## 3. Evidence Translation Patterns

Use only patterns supported by the applicant's record.

| Applicant evidence | Credible semiconductor connection | Avoided leap |
|---|---|---|
| DFT／第一原理計算 | adsorption energy, reaction path, defect/interface electronic structure | claiming direct mass-production optimization without process evidence |
| MD／分子動力学 | diffusion, interface dynamics, thermal/mechanical behavior | treating atomic simulation as equivalent to chamber-scale CFD |
| MLIP／機械学習ポテンシャル | larger-scale and longer-time atomistic simulation with validated accuracy | saying “AI solves material development” without validation data |
| ALD/CVD experience | precursor adsorption, ligand removal, nucleation, conformality, process window | claiming experience with every deposition tool or chemistry |
| XPS/FT-IR/GC-MS | chemical state, bonding, surface species, reaction products | claiming electrical performance without electrical measurement |
| Oxide semiconductor / sensor research | surface adsorption, defects, sensors, oxide interfaces | presenting it as advanced logic design experience |
| Python/data analysis | repeatable preprocessing, visualization, anomaly or trend discovery | saying “manufacturing AI” without equipment/process variables |
| Workflow automation / database | workflow automation, traceability, knowledge reuse, reproducibility | claiming autonomous process control without deployment evidence |
| Team/project experience | requirement alignment, experiment planning, failure recovery | replacing technical evidence with generic communication claims |

## 4. Company-Role Research Card

Before a company-specific semiconductor ES, establish:

1. Value-chain position: device, fab, equipment, material, inspection, test, packaging, EDA, component, or automation.
2. Specific business unit and product/process: one or two items verified from current official sources (`中期経営計画`, IR, product/recruiting pages).
3. Customer problem: yield, uniformity, contamination, throughput, reliability, power, heat, design cycle, or supply stability.
4. Target role and verified role pain point: exact recruiting title, expected work, and concrete difficulties from official employee interviews, briefings, or user-supplied review insights (never fabricated, never citing review sites in ES).
5. Culture cues: `求める人物像`, `行動指針`, or team values used to select which 1–2 selling points or episode facets to emphasize.
6. Applicant evidence and granularity-matched transfer: one concrete project, action, result, or judgment, stating which exact stage transfers directly and which requires learning.

If items 2 or 4 are missing, research (or ask the user for login-gated notes) before tailoring. If item 6 is missing, ask the applicant rather than inventing fit.

## 5. Fit Strength

- `direct`: same process, material, instrument, model, or failure mechanism.
- `adjacent`: same scientific principle or workflow in a different application; explain the transfer.
- `developmental`: interest plus foundational study but no applied evidence; state a learning plan modestly.

Do not describe an adjacent or developmental fit as direct experience.

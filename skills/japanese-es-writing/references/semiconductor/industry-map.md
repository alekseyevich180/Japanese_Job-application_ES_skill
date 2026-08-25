# Semiconductor Industry Map for ES Work

This reference supplies the minimum industry model needed to write a technically credible ES. It is not a textbook and must not replace current company research.

## 1. Read the Industry in Six Layers

```text
End market
→ semiconductor product
→ design and IP
→ wafer fabrication
→ packaging and test
→ equipment, materials, components, software, and factory systems
```

External forces—inventory cycles, capital expenditure, export controls, energy cost, and industrial policy—affect each layer differently. Avoid saying “the semiconductor industry is growing” without identifying the product and value-chain segment.

## 2. Product Families

| Product family | Function and typical application | What firms compete on |
|---|---|---|
| Logic | CPU, GPU, SoC, MCU, FPGA, ASIC, networking | architecture, power/performance, software ecosystem, process and packaging |
| Memory | DRAM, NAND, HBM | bit cost, bandwidth, yield, process generation, supply discipline |
| Analog | power management, ADC/DAC, interfaces, signal conditioning | precision, reliability, portfolio, customer qualification, long supply life |
| Power | MOSFET, IGBT, SiC MOSFET, GaN HEMT, modules | breakdown voltage, on-resistance, switching loss, heat, packaging, reliability |
| Sensors/MEMS | image, inertial, pressure, gas, microphone, biosensing | sensitivity, noise, selectivity, integration, calibration, reliability |
| RF/optoelectronics | RF front-end, laser, detector, VCSEL, silicon photonics | frequency/optical performance, materials, packaging, system integration |

“Advanced node” is not a synonym for “more valuable.” Mature and specialty processes remain essential for analog, power, automotive, sensor, RF, and industrial products.

## 3. Business and Supply-Chain Roles

| Role | Japanese wording | Main value drivers |
|---|---|---|
| Fabless | ファブレス半導体企業 | product definition, architecture, IP, verification, software, customer fit |
| Foundry | 半導体受託製造／ファウンドリ | process technology, yield, capacity, ecosystem, confidentiality, delivery |
| IDM | 垂直統合型デバイスメーカー／IDM | device–process–material integration, manufacturing and product portfolio |
| OSAT | 半導体後工程受託企業／OSAT | packaging complexity, test capability, utilization, quality, customer mix |
| Equipment | 半導体製造装置メーカー | process knowledge, installed base, reliability, service, co-development |
| Materials | 半導体材料メーカー | purity, lot consistency, formulation, qualification, switching cost |
| EDA/IP | EDA／半導体IPベンダー | algorithms, design flow, accuracy, interoperability, support ecosystem |
| Components/automation | 部品・搬送・ファクトリーオートメーション | precision, contamination control, uptime, traceability, integration |

## 4. Manufacturing Flow

```text
wafer preparation
→ film formation/oxidation
→ lithography
→ etching
→ ion implantation and thermal processing
→ cleaning
→ CMP
→ inspection and metrology
→ repeat through FEOL/MOL/BEOL
→ wafer test
→ dicing, packaging, final test
```

Important distinctions:

- `FEOL` forms active devices; `MOL` connects device terminals; `BEOL` forms metal interconnects.
- Japanese “後工程” usually means assembly and test, while `BEOL` is the interconnect stage inside wafer fabrication. Do not use them interchangeably.
- Lithography transfers patterns; it is not the entire manufacturing process.
- Yield depends on the interaction of materials, equipment, recipes, metrology, process integration, and variation control.

## 5. Process Logic and Evaluation Language

| Process | Engineering question | Typical evaluation language |
|---|---|---|
| Deposition/ALD/CVD/PVD | Can the required film be formed uniformly and conformally? | film thickness, uniformity, composition, impurity, stress, step coverage, interface |
| Lithography/track | Can the intended pattern be formed with sufficient margin? | critical dimension, overlay, focus, dose, resist profile, stochastic defect |
| Etching | Can the target layer be removed with shape and material selectivity? | etch rate, selectivity, anisotropy, sidewall profile, damage, residue |
| Cleaning | Can contamination be removed without damaging structures? | particle removal, metallic/organic residue, surface condition, pattern collapse |
| CMP | Can the surface be planarized selectively and without defects? | removal rate, selectivity, within-wafer uniformity, scratch, dishing, erosion |
| Inspection/metrology | Can variation and defects be detected early enough to control yield? | sensitivity, throughput, false detection, CD, overlay, film thickness, defect classification |
| Packaging | Can dies, memory, interconnect, heat, and stress be managed as a system? | warpage, thermal resistance, signal/power integrity, bonding yield, reliability |
| Test | Can electrical failures be found efficiently and reproducibly? | coverage, test time, contact stability, temperature control, failure analysis |

## 6. Japanese Industry Strengths Relevant to Applications

Japan has significant positions across semiconductor equipment, silicon wafers, photoresists, high-purity chemicals, CMP materials, sputtering targets, quartz/ceramic components, packaging materials, sensors, power devices, precision motion, and factory automation. Do not convert this into vague praise such as 「日本の高い技術力」. Identify the specific process, material property, equipment capability, or customer problem.

## 7. Business Cycles

Typical transmission:

```text
end-demand change
→ chip orders and inventory
→ fab utilization
→ capital expenditure
→ equipment and material demand
```

The timing differs by logic, memory, automotive, industrial, power, sensor, and packaging markets. For an ES, business-cycle discussion is useful only when it clarifies why a company's stable service revenue, qualification barrier, specialty process, or capacity strategy matters to the desired role.

## 8. Common Misunderstandings to Prevent

- Semiconductor does not mean CPU design only.
- A process-node label such as 2 nm is a technology-generation name, not one physical dimension shared by the entire transistor.
- Advanced lithography alone does not determine manufacturability or yield.
- “Mature node” does not mean technically obsolete.
- Materials are not generic consumables; purity, consistency, interface behavior, and qualification are competitive barriers.
- Simulation is not software operation alone; it links a physical model, parameters, experiment, uncertainty, and an engineering decision.

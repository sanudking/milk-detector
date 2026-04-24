# Adulterant–Parameter Impact Analysis

> A detailed breakdown of how each common adulterant alters the measurable physicochemical parameters of milk, the underlying mechanism, and the typical magnitude of change detected by our sensor array.

---

## 1. Reference Baselines — Pure Milk

| Parameter | Unit | Cow Milk | Buffalo Milk | Toned Milk |
|---|---|---|---|---|
| **pH** | — | 6.50 – 6.90 | 6.40 – 6.80 | 6.50 – 6.90 |
| **Electrical Conductivity** | mS/cm | 4.20 – 5.80 | 4.50 – 6.00 | 4.00 – 5.60 |
| **Density** | g/mL | 1.026 – 1.034 | 1.028 – 1.038 | 1.024 – 1.032 |
| **Turbidity** | NTU | 120 – 250 | 150 – 290 | 100 – 220 |
| **Temperature** | °C | Ambient (18–35) | Ambient (18–35) | Ambient (18–35) |
| **Iodine Reaction** | +/− | Negative | Negative | Negative |

*All conductivity values are normalized to 25 °C using the linear correction factor: `C₂₅ = C_raw / (1 + 0.02 × (T − 25))`.*

---

## 2. Adulterant: **Water** (Dilution)

Typical adulteration concentration: **20 %–45 %** by volume.

| Parameter | Direction | Magnitude (at ~30 % dilution) | Mechanism |
|---|---|---|---|
| **pH** | ↓ Slight decrease | −0.02 to −0.03 | Tap/bore water typically has pH ~7.0, but dilution lowers the concentration of milk's natural phosphate and citrate buffers, slightly destabilising the buffered pH. The net effect is mild and depends on water source. |
| **Conductivity** | ↓↓ Strong decrease | −0.4 to −0.8 mS/cm | Milk's conductivity comes from dissolved ions (Na⁺, K⁺, Cl⁻, lactate, citrate). Water has far fewer ions (~0.05–0.5 mS/cm vs milk's ~5 mS/cm), so dilution directly reduces ionic strength proportionally. |
| **Density** | ↓↓ Strong decrease | −0.003 to −0.007 g/mL | Water has density ≈ 1.000 g/mL; milk ≈ 1.030 g/mL. Mixing brings the density down linearly towards 1.000. At 30 % water, density drops by roughly 0.004–0.005 g/mL. |
| **Turbidity** | ↓↓ Strong decrease | −30 to −60 NTU | Turbidity arises from suspended fat globules and casein micelles. Dilution directly reduces the count of scattering particles per unit volume, causing a proportional decline. |
| **Temperature** | — No change | 0 | Water dilution does not inherently alter temperature (assumes both are at ambient). |
| **Iodine Reaction** | — No change | Negative | Water contains no starch; iodine test remains negative. |

**Detection signature:** Low density + Low conductivity + Low turbidity, all shifting together. This is the strongest multi-parameter "fingerprint" of water dilution.

---

## 3. Adulterant: **Detergent** (Surfactant / Synthetic Milk Agent)

Typical adulteration concentration: **12 %–30 %** by volume.

| Parameter | Direction | Magnitude (at ~20 % conc.) | Mechanism |
|---|---|---|---|
| **pH** | ↑↑ Strong increase | +0.25 to +0.55 | Most household and industrial detergents are strongly alkaline (pH 10–12), containing sodium hydroxide or sodium carbonate. Even small additions overwhelm milk's weak phosphate buffer and push pH sharply upward. |
| **Conductivity** | ↑↑↑ Very strong increase | +0.6 to +1.3 mS/cm | Detergents are rich in ionic surfactants (sodium dodecyl sulfate, sodium stearate) and inorganic salts (Na₂CO₃, Na-tripolyphosphate). These dissociate fully in aqueous milk, dramatically raising ionic conductivity. |
| **Turbidity** | ↑↑ Moderate increase | +15 to +35 NTU | Surfactant micelles and emulsified detergent particles scatter light, increasing turbidity. Additionally, the alkaline shift can partially denature casein, creating extra colloidal particles. |
| **Density** | — Negligible | ≈ 0 | Liquid detergent density (≈ 1.03–1.06 g/mL) is close to milk's, so the net density change is minimal and often masked by noise. |
| **Temperature** | — No change | 0 | No exothermic/endothermic reaction at these dilutions. |
| **Iodine Reaction** | — No change | Negative | No starch present; iodine test is unaffected. |

**Detection signature:** Alkaline pH spike + High conductivity — these two together are highly specific to detergent contamination. Turbidity may rise modestly.

---

## 4. Adulterant: **Urea** (CO(NH₂)₂)

Typical adulteration concentration: **12 %–30 %** by weight.

| Parameter | Direction | Magnitude (at ~20 % conc.) | Mechanism |
|---|---|---|---|
| **pH** | ↑ Moderate increase | +0.10 to +0.25 | Urea is a weak base. In aqueous solution it slowly hydrolyses: CO(NH₂)₂ + H₂O → 2NH₃ + CO₂. The released ammonia (NH₃) converts to ammonium hydroxide, raising pH. The effect is milder than detergent because the hydrolysis is slow at room temperature and urea itself is nearly neutral. |
| **Conductivity** | ↓↓ Strong decrease | -0.4 to -0.8 mS/cm | While hydrolysis produces NH₄⁺ and HCO₃⁻ ions, electrochemical impedance studies show urea causes a marked decrease in overall conductivity due to the formation of urea aggregates that hinder ion transport. The net effect is a significant decrease. |
| **Density** | ↑ Slight increase | +0.0007 to +0.0015 g/mL | Urea has a molecular weight of 60 g/mol and its solutions are denser than water. Adding urea to milk slightly increases the overall density, but the magnitude is small and often within natural variation. |
| **Turbidity** | ↑ Slight increase | +3 to +8 NTU | Dissolved urea is transparent, but its hydrolysis products (ammonium carbonate precipitates) can create faint turbidity. Additionally, the pH shift may cause minor casein destabilisation. Effect is subtle. |
| **Temperature** | — No change | 0 | Urea dissolution is slightly endothermic but thermally insignificant at these concentrations. |
| **Iodine Reaction** | — No change | Negative | No starch; iodine test is unaffected. |

**Detection signature:** Low conductivity with a mild pH increase and slightly elevated density. This distinguishes urea from detergent (which causes both pH and conductivity to spike together) and from simple water dilution (which drops conductivity but also drops density).

---

## 5. Adulterant: **Starch** (C₆H₁₀O₅)ₙ

Typical adulteration concentration: **15 %–40 %** by weight.

| Parameter | Direction | Magnitude (at ~25 % conc.) | Mechanism |
|---|---|---|---|
| **pH** | — Negligible | ≈ 0 | Starch is a neutral polysaccharide. It has no ionizable groups and does not participate in acid-base chemistry. pH remains essentially unchanged. |
| **Conductivity** | ↑ Slight increase | +0.1 to +0.3 mS/cm | Pure starch is non-ionic, but commercial starch preparations often contain trace minerals and processing salts. Additionally, the increased viscosity slightly alters ion mobility. Net effect is small. |
| **Density** | ↑↑ Moderate increase | +0.001 to +0.003 g/mL | Starch granules are denser than milk serum (starch bulk density ≈ 1.5 g/cm³). Suspending starch in milk measurably increases the mixture's density, roughly proportional to the amount added. |
| **Turbidity** | ↑↑↑ Very strong increase | +50 to +120 NTU | Starch granules (5–100 μm diameter) are potent light scatterers. Even a small addition creates a dramatic, visible increase in turbidity — this is the most obvious physical sign of starch adulteration. |
| **Temperature** | — No change | 0 | No significant thermal effect at room temperature. |
| **Iodine Reaction** | ↑↑↑ **Positive** | Strong blue-black color | The iodine–starch reaction is the gold standard chemical test. Iodine (I₂) inserts into the helical structure of amylose (a starch component), forming a deep blue charge-transfer complex. This is nearly 100 % specific and detectable at concentrations as low as 0.005 %. Our system reports positive iodine reaction with >95 % reliability at typical adulteration levels. |

**Detection signature:** Very high turbidity + High density + **Positive iodine reaction**. The iodine test alone is near-conclusive for starch. Turbidity and density provide corroborating evidence.

---

## 6. Adulterant: **Salt** (NaCl) — Rule-based detection

> Note: Salt detection is handled by the rule-based engine rather than the ML model.

| Parameter | Direction | Magnitude | Mechanism |
|---|---|---|---|
| **pH** | — No change | ≈ 0 | NaCl is a neutral salt formed from a strong acid (HCl) and a strong base (NaOH). It does not hydrolyse and has zero effect on pH. |
| **Conductivity** | ↑↑↑ Very strong increase | +0.9 to +2.0 mS/cm | NaCl dissociates completely into Na⁺ and Cl⁻ ions, both of which have high ionic mobility. This is the single most conductivity-increasing adulterant per gram added. |
| **Density** | ↑ Slight increase | +0.001 to +0.002 g/mL | NaCl solutions are denser than water, and adding salt slightly increases overall density. |
| **Turbidity** | — No change | ≈ 0 | NaCl dissolves completely; no particulate matter is added. |
| **Temperature** | — No change | 0 | Dissolution is mildly endothermic but negligible. |
| **Iodine Reaction** | — No change | Negative | No starch; no effect. |

**Detection signature:** High conductivity with **no pH shift whatsoever**. This is the key distinguisher from urea (which also raises conductivity but shifts pH) and detergent (which raises both dramatically).

---

## 7. Summary Heatmap — Parameter Changes by Adulterant

| Adulterant | pH | Conductivity | Density | Turbidity | Iodine |
|---|---|---|---|---|---|
| **Water** | ↓ Slight | ↓↓ Strong | ↓↓ Strong | ↓↓ Strong | — |
| **Detergent** | ↑↑ Strong | ↑↑↑ Very strong | — Negligible | ↑↑ Moderate | — |
| **Urea** | ↑ Moderate | ↓↓ Strong | ↑ Slight | ↑ Slight | — |
| **Starch** | — None | ↑ Slight | ↑↑ Moderate | ↑↑↑ Very strong | ✅ **Positive** |
| **Salt** | — None | ↑↑↑ Very strong | ↑ Slight | — None | — |

### Key Differentiators at a Glance

| Question | Answer |
|---|---|
| Is conductivity high but pH unchanged? | → **Salt** |
| Is both pH and conductivity very high? | → **Detergent** |
| Is conductivity very low with a mild pH shift and elevated density? | → **Urea** |
| Is everything (density, conductivity, turbidity) below normal? | → **Water dilution** |
| Is turbidity extremely high and iodine positive? | → **Starch** |

---

## 8. Mixed Adulteration

In practice, adulterants are sometimes combined — most commonly **water dilution + a masking agent** (starch to restore density/turbidity, or salt/urea to restore conductivity).

| Combination | What Happens | Detection Difficulty |
|---|---|---|
| Water + Starch | Water lowers density/conductivity, starch raises density/turbidity back. Net effect: near-normal density but abnormal conductivity + positive iodine. | **Medium** — iodine test catches the starch. |
| Water + Salt | Water lowers everything, salt restores conductivity. Net effect: low density, low turbidity, but normal conductivity. | **Medium** — density and turbidity are still suppressed. |
| Water + Urea | Water lowers density and conductivity. Urea drops conductivity further but restores some density and raises pH slightly. Net effect: low or near-normal density, very low conductivity, slight pH elevation. | **Hard** — requires careful multi-parameter analysis. |
| Water + Detergent | Water lowers density, detergent raises pH and conductivity. Net effect: low density but elevated pH + conductivity. | **Medium** — pH and conductivity spike despite low density. |

Our system flags **mixed adulteration** when two or more individual adulterant scores exceed the 0.45 confidence threshold simultaneously.

---

## 9. Quantitative Model Coefficients

These are the exact linear coefficients used in our synthetic data generation model, representing the per-unit-concentration change in each parameter:

```
Adulterant       |  Δ pH       |  Δ Conductivity  |  Δ Density      |  Δ Turbidity     |  Iodine P(+)
─────────────────|─────────────|──────────────────|─────────────────|──────────────────|──────────────
Water            |  −0.06 × c  |  −1.80 × c mS/cm |  −0.015 × c g/mL|  −130.0 × c NTU  |  —
Detergent        |  +1.80 × c  |  +4.20 × c mS/cm |  ≈ 0             |  +120.0 × c NTU  |  —
Urea             |  +0.90 × c  |  −1.80 × c mS/cm |  +0.0040 × c    |  +15.0 × c NTU   |  —
Starch           |  ≈ 0        |  +0.90 × c mS/cm |  +0.008 × c     |  +300.0 × c NTU  |  0.75 + 0.22c
Salt (rules)     |  0          |  high             |  slight ↑        |  0               |  —
```

Where **c** = adulterant concentration as a fraction (e.g., 0.30 = 30 %).

**Example calculation:** 25 % water dilution (c = 0.25) in cow milk (baseline density 1.0305):
- Δ Density = −0.015 × 0.25 = **−0.00375 g/mL** → resulting density ≈ **1.027 g/mL**
- Δ Conductivity = −1.80 × 0.25 = **−0.45 mS/cm** → resulting conductivity ≈ **4.55 mS/cm**
- Δ Turbidity = −130.0 × 0.25 = **−32.5 NTU** → resulting turbidity ≈ **152.5 NTU**

---

## 10. How the AI Model Works (In Simple Terms)

If you have no technical background, here is exactly how this system works from start to finish:

1. **Sensor Measurement:** A hardware probe is dipped into the milk. It instantly measures 5 physical properties: pH, electrical conductivity, density, turbidity (cloudiness), and temperature.
   
2. **Data Cleanup:** Temperature naturally changes things (warm milk conducts electricity better than cold milk). The system uses physics to "normalize" all readings, as if the milk were perfectly resting at 25 °C. 

3. **Dual-Layer Brain:** The cleaned data is then sent through a two-step brain:
   * **Step 1: The Rule Check.** It runs down a logical "checklist" (e.g., *Is conductivity super low? Is density crashed? That's water.*). It looks for obvious, extreme rule violations.
   * **Step 2: The Machine Learning (AI) Core.** Sometimes adulteration is tiny or mixed, making it sneaky. Our AI (a "Random Forest" model) has been trained on 12,000 different simulated combinations of milk and chemicals. It looks at the *invisible relationships* between all the sensors at once—something humans can't quickly see.

4. **The Output:** The system instantly cross-references the answers from Step 1 and Step 2. It then prints out exactly **what** the adulterant is (e.g., Detergent) and **how sure** it is (e.g., 95% Confidence). 

*This document serves as the scientific basis for both the rule-based detection engine and the Random Forest ML model used in the Milk Adulteration Detection System.*

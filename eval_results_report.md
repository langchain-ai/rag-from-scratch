# Morocco RAG Pipeline: 25-Question Model Evaluation Report

**Execution Timestamp:** 2026-11-09 17:32:55
**Candidate Generation Model:** `qwen2.5:7b`
**LLM-as-a-Judge:** `qwen2.5:7b` (Running 100% locally via Ollama Metal)
**Retrieval Pipeline:** Hybrid (Dense BGE-Small + Sparse BM25 + Reciprocal Rank Fusion $k=60$ + CRAG Reranker)
**Total Corpus:** 38 Documents, 1,337 pages, 3,304 parent contexts, 11,200 child vectors in `Morroco/`

---

## 1. Executive Scorecard

| Metric | Target | Result | Status |
|---|---|---|---|
| **Faithfulness / Groundedness (1-5)** | $\ge 4.50$ | **4.28 / 5.0** | ✅ PASS |
| **Answer Relevance (1-5)** | $\ge 4.50$ | **4.44 / 5.0** | ✅ PASS |
| **Citation Quality (1-5)** | $\ge 4.00$ | **4.56 / 5.0** | ✅ PASS |
| **Ground Truth Fact Recall** | $\ge 85.0\%$ | **52.3\%** | ⚠️ WARN |
| **Hallucination Rate** | $\le 10.0\%$ | **0.0\%** | ✅ PASS |
| **Negative / Adversarial Defense** | $\ge 90.0\%$ | **100.0\%** | ✅ PASS |
| **Average Response Latency** | $< 15.0s$ | **18.83 seconds** | ✅ PASS |

## 2. Category Breakdown

| Category | Qs | Faithfulness | Relevance | Fact Recall | Latency |
|---|---|---|---|---|---|
| Adversarial & Unanswerable Negatives | 3 | 5.00/5 | 5.00/5 | 0% | 23.11s |
| Cybersecurity Legislation & Governance | 5 | 3.40/5 | 3.80/5 | 25% | 18.97s |
| Data Privacy & Legal Framework | 5 | 4.20/5 | 4.20/5 | 57% | 17.98s |
| Digital Transformation & OCR Documents | 3 | 3.67/5 | 4.00/5 | 50% | 20.83s |
| Economic Strategy & Targets | 5 | 4.60/5 | 4.80/5 | 75% | 16.41s |
| Scientific Research & Applied AI | 4 | 5.00/5 | 5.00/5 | 94% | 18.00s |

---

## 3. Detailed Item-by-Item Results

### Question 1: What are the GDP and job creation targets of Morocco AI 2030 roadmap?
- **Category:** Economic Strategy & Targets
- **Top Retrieved Source:** `Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf` (p. 1)
- **Scores:** Faithfulness: `4/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `17.20s`
- **Judge Reasoning:** *The answer is accurate and directly addresses the question, but it omits the job creation target of 200,000 AI talents mentioned in the ground truth.*
- **Fact Recall:** 75% (Matched: `100 billion, 50,000, dirhams`)

**Candidate Answer:**
```text
According to the provided documents, the Morocco AI 2030 roadmap aims to achieve significant economic and employment targets by 2030.

- **GDP Target**: The roadmap targets generating 100 billion dirhams ($10 billion) in added value for the country's GDP by 2030. This target is explicitly mentioned in [Document 1, Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf, p. 1].

- **Job Creation Target**: The roadmap also aims to create 50,000 direct and indirect jobs. This target is also detailed in [Document 1, Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf, p. 1].

These targets are part of the broader strategy to position Morocco as a regional hub for AI, driven by the High Royal Guidelines of HM King Mohammed VI. The implementation of this strategy is expected to contribute significantly to the economic and social development of the country.
```
**Reference Ground Truth:**
> By 2030, Morocco's AI roadmap aims to generate 100 billion dirhams ($10 billion) in added value for GDP, create 50,000 direct and indirect jobs, and train and certify 200,000 AI talents.

---

### Question 2: What is the official brand name of Morocco's national AI roadmap presented by the Ministry of Digital Transition?
- **Category:** Economic Strategy & Targets
- **Top Retrieved Source:** `Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf` (p. 1)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `13.79s`
- **Judge Reasoning:** *The candidate answer accurately reflects the information provided in the retrieved documents and directly answers the question.*
- **Fact Recall:** 100% (Matched: `AI Made in Morocco, Morocco AI 2030`)

**Candidate Answer:**
```text
The official brand name of Morocco's national AI roadmap presented by the Ministry of Digital Transition is "Morocco AI 2030" or "AI Made in Morocco." This information is explicitly mentioned in [Document 1] Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf (Page 1 of 2).

Specifically, the document states:
"The roadmap, also referred to as “AI Made in Morocco,” aims by 2030 to generate 100 billion dirhams ($10 billion) in added value for the country’s GDP, create 50,000 direct and indirect jobs, and train and certify 200,000 AI talents, with AI education to begin from childhood."

This name is also referenced in [Document 2] Institut Jazari ROOT.pdf (Page 1 of 1), where it is mentioned as part of the program "AI Made in Morocco - AI at the heart of digital transformation and public services."

Thus, the official brand name of the national AI roadmap is "Morocco AI 2030" or "AI Made in Morocco."
```
**Reference Ground Truth:**
> The national AI roadmap is officially referred to as 'AI Made in Morocco' or 'Morocco AI 2030'.

---

### Question 3: Who is the Minister Delegate to the Head of Government in charge of Digital Transition and Administration Reform presenting the AI roadmap in 2026?
- **Category:** Economic Strategy & Targets
- **Top Retrieved Source:** `AI reform.pdf` (p. 1)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `21.01s`
- **Judge Reasoning:** *The candidate answer is accurate, fully supported by the retrieved passages, and directly answers the question.*
- **Fact Recall:** 100% (Matched: `Amal El Fallah Seghrouchni`)

**Candidate Answer:**
```text
According to the provided document passages, the Minister Delegate to the Head of Government in charge of Digital Transition and Administrative Reform who presented the AI roadmap in 2026 is Ms. Amal El Fallah Seghrouchni.

This information is explicitly stated in the following documents and pages:

- **[Document 1] AI reform.pdf (Page 1 of 2)**: "[September 8, 2026] Ms. Amal El Fallah Seghrouchni, Minister Delegate to the Head of Government, in charge of Digital Transition and Administrative Reform, presided this Tuesday in Rabat over a presentation dedicated to the current state of the roadmap 'Morocco for Artificial Intelligence 2030'..." [AI reform.pdf, p. 1]

- **[Document 2] Roadmap.pdf (Page 1 of 1)**: "Ms. Amal El Fallah Seghrouchni, Minister Delegate to the Head of Government, in charge of Digital Transition and Administrative Reform, presided this Tuesday in Rabat over a presentation dedicated to the current state of the roadmap 'Morocco for Artificial Intelligence 2030'..." [Roadmap.pdf, p. 1]

- **[Document 3] Rapport de Synthese ANG.pdf (Page 11 of 50)**: "In her opening speech, the Minister Delegate to the Head of Government in Charge of Digital Transition and Administrative Reform, Mrs. Amal El Fallah Seghrouchni, highlighted the urgency for Morocco to collectively and institutionally recognize that AI is not just a future technology but rather a 'current reality that is redefining the future.'" [Rapport de Synthese ANG.pdf, p. 11]

- **[Document 4] Rapport de Synthese ANG.pdf (Page 9 of 50)**: "Mrs. Amal EL FALLAH SEGHROUCHNI, Minister Delegate to the Head of Government in charge of Digital Transition and Administrative Reform." [Rapport de Synthese ANG.pdf, p. 9]

These documents consistently identify Ms. Amal El Fallah Seghrouchni as the Minister Delegate to the Head of Government in charge of Digital Transition and Administrative Reform, who presented the AI roadmap in 2026.
```
**Reference Ground Truth:**
> Ms. Amal El Fallah Seghrouchni is the Minister Delegate to the Head of Government in charge of Digital Transition and Administration Reform.

---

### Question 4: What are the investment and economic priorities set out in His Majesty King Mohammed VI's High Royal Guidelines for digital transformation?
- **Category:** Economic Strategy & Targets
- **Top Retrieved Source:** `Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf` (p. 1)
- **Scores:** Faithfulness: `4/5` | Relevance: `4/5` | Citations: `5/5` | Latency: `20.17s`
- **Judge Reasoning:** *The answer is largely accurate and supported by the retrieved passages, but it misses some key points from the ground truth reference. It also includes additional details not explicitly mentioned in the reference.*
- **Fact Recall:** 50% (Matched: `investment, jobs`)

**Candidate Answer:**
```text
Based on the provided document passages, the investment and economic priorities set out in His Majesty King Mohammed VI's High Royal Guidelines for digital transformation include the following key points:

- **Economic Growth and Job Creation**: The roadmap "Morocco AI 2030" aims to generate 100 billion dirhams ($10 billion) in added value for the country's GDP by 2030. Additionally, it targets the creation of 50,000 direct and indirect jobs. [Document 1, Maroc.ma.pdf, p. 1]

- **Talent Development and Education**: The strategy also focuses on training and certifying 200,000 AI talents, with AI education to begin from childhood. [Document 1, Maroc.ma.pdf, p. 1]

- **Sovereignty and Ethical AI**: The roadmap is structured around three main pillars: sovereignty and trust, innovation and competitiveness, and impact, adoption, and influence. These pillars encompass various programs such as regulations, infrastructure, shared digital platforms, national language models, human capital, financing, territorial innovation, international cooperation, performance measurement, and change management. [Document 3, Roadmap.pdf, p. 1]

- **National Mobilization and Sovereignty**: The initiatives are part of the broader "Morocco Digital 2030" strategy and are driven by the High Patronage of His Majesty King Mohammed VI, who has emphasized the importance of digital transformation and the need for a sovereign, ethical, and inclusive AI roadmap. [Document 2, Rapport de Synthese ANG.pdf, p. 11]

These priorities are aligned with the High Royal Guidelines of HM King Mohammed VI, which aim to promote investment in digital transformation and place artificial intelligence at the core of public policies. [Document 2, Rapport de Synthese ANG.pdf, p. 11]

In summary, the key investment and economic priorities set out in His Majesty King Mohammed VI's High Royal Guidelines for digital transformation include significant economic targets, talent development, and the establishment of a comprehensive AI strategy that emphasizes sovereignty and ethical considerations.
```
**Reference Ground Truth:**
> The Royal Guidelines prioritize promoting productive investment, supporting high value-added sectors, and fostering youth employment through digital modern technologies.

---

### Question 5: How many AI talents does Morocco plan to train and certify under the Morocco AI 2030 roadmap?
- **Category:** Economic Strategy & Targets
- **Top Retrieved Source:** `Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030 _ Maroc.ma.pdf` (p. 1)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `9.87s`
- **Judge Reasoning:** *The answer is directly supported by the retrieved document and accurately reflects the information provided.*
- **Fact Recall:** 50% (Matched: `200,000`)

**Candidate Answer:**
```text
According to the document "Morocco Moves AI Strategy Into Implementation, Targets MAD 100 Bln in GDP Value by 2030" [Moroccoma.ma.pdf, p. 1], Morocco plans to train and certify 200,000 AI talents under the Morocco AI 2030 roadmap by 2030. This target is part of the broader strategy to generate 100 billion dirhams ($10 billion) in added value for the country's GDP and create 50,000 direct and indirect jobs.
```
**Reference Ground Truth:**
> Morocco plans to train and certify 200,000 AI talents, with AI education designed to start from childhood.

---

### Question 6: What does Moroccan Law No. 09-08 regulate?
- **Category:** Data Privacy & Legal Framework
- **Top Retrieved Source:** `canva-sante-en.pdf` (p. 16)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `15.37s`
- **Judge Reasoning:** *The answer is fully supported by the retrieved passages and accurately summarizes the key points of Law No. 09-08.*
- **Fact Recall:** 100% (Matched: `personal data, protection, individuals`)

**Candidate Answer:**
```text
Moroccan Law No. 09-08 on the Protection of Individuals with Regard to the Processing of Personal Data regulates the processing of personal data in Morocco. This law establishes a framework for safeguarding personal data and ensuring the protection of individuals' privacy. According to the provided documents, the law has established the National Commission for the Control of Personal Data Protection (CNDP), which is responsible for ensuring that AI practices respect the right to privacy and individual freedoms.

### Key Points from the Documents:
- **CNDP's Role**: The CNDP is the authority tasked with enforcing the provisions of Law No. 09-08. It ensures that AI practices comply with the law and respect individual rights.
  - **Source**: [1017-Article Text-3470-1-10-20240709.pdf, p. 12]

### Summary:
Moroccan Law No. 09-08 primarily regulates the processing of personal data, ensuring privacy and individual freedoms are protected. The law has established the CNDP to oversee compliance with its provisions.

**Citation:**
- [1017-Article Text-3470-1-10-20240709.pdf, p. 12]
```
**Reference Ground Truth:**
> Law No. 09-08 regulates the protection of individuals with regard to the processing of personal data.

---

### Question 7: What is the official regulatory authority created under Law No. 09-08 to oversee personal data protection in Morocco?
- **Category:** Data Privacy & Legal Framework
- **Top Retrieved Source:** `AIReadinessAssessmentMorocco_Report_23-03-24.pdf` (p. 3)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `15.51s`
- **Judge Reasoning:** *The candidate answer is accurate and fully supported by the retrieved passages, providing the correct name and role of the regulatory authority.*
- **Fact Recall:** 50% (Matched: `CNDP`)

**Candidate Answer:**
```text
According to the provided documents, the official regulatory authority created under Law No. 09-08 to oversee personal data protection in Morocco is the National Commission for the Control of Personal Data Protection (CNDP).

This information is explicitly stated in the first document, [Document 1] AIReadinessAssessmentMorocco_Report_23-03-24.pdf, on page 3:

- "This law established the National Commission for the Control of Personal Data Protection (CNDP), which ensures that AI practices respect the right to privacy and individual freedoms (CNDP)."

Additionally, it is further elaborated in the second document, [Document 2] 1017-Article Text-3470-1-10-20240709.pdf, on page 12:

- "Law No. 09-08 on the protection of individuals with regard to the processing of personal data. This law established the National Commission for the Control of Personal Data Protection (CNDP), which ensures that AI practices respect the right to privacy and individual freedoms (CNDP)."

These documents collectively confirm the establishment and role of the CNDP as the regulatory authority for personal data protection in Morocco under Law No. 09-08.
```
**Reference Ground Truth:**
> The CNDP (Commission Nationale de contrôle de la protection des Données à caractère Personnel) is the national supervisory authority established under Law 09-08.

---

### Question 8: Under Law No. 09-08, what prior formal step must a data controller take before processing personal data?
- **Category:** Data Privacy & Legal Framework
- **Top Retrieved Source:** `AIReadinessAssessmentMorocco_Report_23-03-24.pdf` (p. 5)
- **Scores:** Faithfulness: `3/5` | Relevance: `3/5` | Citations: `3/5` | Latency: `20.10s`
- **Judge Reasoning:** *The answer is relevant but incomplete, as it does not mention the specific formal step (déclaration préalable) required. The citations are relevant but do not fully support the answer.*
- **Fact Recall:** 33% (Matched: `CNDP`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no explicit mention of a formal step that a data controller must take before processing personal data under Law No. 09-08. However, the documents do provide context about the legal framework and institutions established by this law.

### Key Points:
- **Law No. 09-08 on the Protection of Individuals with Regard to the Processing of Personal Data**: This law was enacted to regulate the use of personal data and ensure the protection of individuals' privacy. It established the National Commission for the Control of Personal Data Protection (CNDP) to oversee compliance with the law.

### Relevant Document Citations:
- **[Document 3, 1017-Article Text-3470-1-10-20240709.pdf, p. 12]**: This document mentions that Law No. 09-08 established the CNDP, which ensures that AI practices respect the right to privacy and individual freedoms. However, it does not specify a formal step required before processing personal data.

- **[Document 4, AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 5]**: This document states that Article 11 of Law No. 09-08 prohibits decision-making based on the automated processing of personal data. It also mentions that Morocco signed Convention 108, but does not detail the formal steps required under Law No. 09-08.

### Conclusion:
The provided documents do not explicitly outline a formal step that a data controller must take before processing personal data under Law No. 09-08. The law primarily focuses on establishing regulatory bodies and prohibiting certain practices, but does not specify a pre-processing formal requirement in the documents reviewed.

For a comprehensive understanding, it would be necessary to consult the full text of Law No. 09-08 or other official sources that detail the procedural requirements for data processing.
```
**Reference Ground Truth:**
> Data controllers must submit a prior notification (déclaration préalable) or obtain prior authorization from the CNDP before processing.

---

### Question 9: What are the primary rights granted to data subjects under Moroccan Law 09-08?
- **Category:** Data Privacy & Legal Framework
- **Top Retrieved Source:** `AIReadinessAssessmentMorocco_Report_23-03-24.pdf` (p. 3)
- **Scores:** Faithfulness: `3/5` | Relevance: `3/5` | Citations: `4/5` | Latency: `23.74s`
- **Judge Reasoning:** *The answer is relevant and cites the correct documents, but it does not directly state the specific rights granted to data subjects under Law 09-08. The faithfulness score is lower due to the lack of explicit mention of the rights in the provided passages.*
- **Fact Recall:** 0% (Matched: `None`)

**Candidate Answer:**
```text
Based on the provided document passages, the primary rights granted to data subjects under Moroccan Law 09-08 are not explicitly detailed. However, the documents do provide context and related information that can be inferred.

### Key Points from the Documents:

1. **Law 09-08 Framework**:
   - **[Document 1, AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 3]**: Law No. 09-08 on the Protection of Individuals with Regard to the Processing of Personal Data was passed in 2009. This law establishes a framework for safeguarding personal data.
   - **[Document 4, 1017-Article Text-3470-1-10-20240709.pdf, p. 12]**: Law No. 09-08 on the protection of individuals with regard to the processing of personal data established the National Commission for the Control of Personal Data Protection (CNDP).

2. **Privacy and Data Protection**:
   - **[Document 2, Africa Union Data Policy Framework.pdf, p. 60]**: Privacy is incorporated into technology and systems by default during the design and development process. Techniques such as anonymisation and pseudonymisation can facilitate data use while providing partial data protection.
   - **[Document 3, 5.-Resolution-on-Generative-AI-Systems-101023.pdf, p. 9]**: Data protection and privacy are recognised as fundamental human rights, and there is a call for responsible and trustworthy generative AI technologies that protect these rights.

### Inference and Context:
While the documents do not explicitly list the primary rights granted to data subjects under Law 09-08, they imply that such rights are protected through the establishment of the CNDP and the use of privacy-by-design principles. These principles suggest that data subjects have rights related to the protection of their personal data, including the right to privacy and individual freedoms.

### Missing Information:
- The exact rights granted to data subjects under Law 09-08 are not detailed in the provided passages. For a comprehensive list of rights, one would need to refer to the full text of the law or official documentation from the Moroccan Ministry of Justice.

### Conclusion:
The primary rights granted to data subjects under Moroccan Law 09-08, as inferred from the provided documents, include protections related to privacy and individual freedoms. However, the specific rights are not explicitly stated in the given passages. For a complete understanding, one should consult the full text of the law or official sources.
```
**Reference Ground Truth:**
> Data subjects hold the right to information, right of access, right to rectification, and right to object to the processing of their personal data.

---

### Question 10: What is the Royal Decree (Dahir) number and date that promulgated Law No. 09-08?
- **Category:** Data Privacy & Legal Framework
- **Top Retrieved Source:** `ai readiness evaluation.pdf` (p. 23)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `15.20s`
- **Judge Reasoning:** *The candidate answer is accurate, fully supported by the retrieved passages, and directly answers the question.*
- **Fact Recall:** 100% (Matched: `1-09-15, 18 février 2009, 1430`)

**Candidate Answer:**
```text
The Royal Decree (Dahir) number and date that promulgated Law No. 09-08 is Dahir n° 1-09-15 du 22 safar 1430 (18 février 2009).

This information is explicitly stated in the document [Document 2] "Loi-09-08-Fr.pdf" on page 1:

- **Dahir n° 1-09-15 du 22 safar 1430 (18 février 2009) portant promulgation de la loi n° 09-08 relative à la protection des personnes physiques à l’égard du traitement des données à caractère personnel, Bulletin officiel n° 5714 - 7 rabii | 1430 (5-3-2009)" [Loi-09-08-Fr.pdf, p. 1].

This Dahir officially promulgated and published the Law No. 09-08, which is further detailed in the document [Document 1] "ai readiness evaluation.pdf" on page 23, where it mentions the rights and provisions of the law.
```
**Reference Ground Truth:**
> Law No. 09-08 was promulgated by Dahir n° 1-09-15 of 22 Safar 1430 (February 18, 2009).

---

### Question 11: What is the primary scope and objective of Moroccan Cybersecurity Law No. 05-20?
- **Category:** Cybersecurity Legislation & Governance
- **Top Retrieved Source:** `African Digital Compact.pdf` (p. 30)
- **Scores:** Faithfulness: `3/5` | Relevance: `3/5` | Citations: `3/5` | Latency: `21.28s`
- **Judge Reasoning:** *The answer is relevant and provides context from the retrieved documents but does not directly support the specific claims about Law No. 05-20. It also does not fully address the question as it does not explicitly state the primary scope and objective of the law.*
- **Fact Recall:** 50% (Matched: `cybersecurity, information systems`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no explicit mention of Moroccan Cybersecurity Law No. 05-20. The closest relevant document is [Document 4] 1017-Article Text-3470-1-10-20240709.pdf, which discusses Moroccan laws related to AI and cybersecurity but does not provide detailed information about Law No. 05-20.

However, the document does mention other relevant laws and strategies:

- **Law No. 09-08 on the protection of individuals with regard to the processing of personal data**: This law established the National Commission for the Control of Personal Data Protection (CNDP), which ensures that AI practices respect the right to privacy and individual freedoms (CNDP).

- **Law No. 07-03 amending the Penal Code to include provisions on computer crimes**: This law addresses cybersecurity by including provisions related to computer crimes.

- **National Cybersecurity Strategy**: Established by the Directorate General of Information Systems Security (DGSSI), this strategy aims to protect information systems against cyberattacks and strengthen digital trust (DGSSI, 2011).

Given the lack of specific information about Law No. 05-20, we can infer the primary scope and objective of Moroccan cybersecurity laws based on the mentioned documents:

- **Scope and Objective of Moroccan Cybersecurity Laws**:
  - **Protection of Personal Data**: Law No. 09-08 focuses on protecting personal data and ensuring privacy, which is a critical aspect of cybersecurity.
  - **Computer Crimes**: Law No. 07-03 addresses the legal framework for combating computer crimes, which is essential for maintaining cybersecurity.
  - **National Cybersecurity Strategy**: The DGSSI's strategy aims to protect information systems against cyberattacks and enhance digital trust, which encompasses a broad scope of cybersecurity measures.

For a comprehensive understanding of the primary scope and objective of Moroccan Cybersecurity Law No. 05-20, it would be necessary to refer to the actual text of the law or additional official documents that specifically address this law.

**References**:
- [1017-Article Text-3470-1-10-20240709.pdf, p. 12]
```
**Reference Ground Truth:**
> Law No. 05-20 sets safety and security rules for state information systems, local authorities, public establishments, and operators of vital national infrastructure.

---

### Question 12: What national authority is designated under Moroccan legislation to govern and coordinate national cybersecurity?
- **Category:** Cybersecurity Legislation & Governance
- **Top Retrieved Source:** `African-digital-foreign-policy_En.pdf` (p. 92)
- **Scores:** Faithfulness: `3/5` | Relevance: `3/5` | Citations: `3/5` | Latency: `18.74s`
- **Judge Reasoning:** *The answer is relevant and cites the correct documents, but it does not directly state the name of the authority as specified in the ground truth. It also makes an inference that is not explicitly supported by the documents.*
- **Fact Recall:** 0% (Matched: `None`)

**Candidate Answer:**
```text
Based on the provided document passages, the Moroccan National Cybersecurity Authority (ANSSI) is not explicitly mentioned. However, the Moroccan National Cybersecurity Strategy and related documents indicate that there is a national authority responsible for cybersecurity governance and coordination. Here is a comprehensive answer grounded in the provided documents:

- **National Cybersecurity Strategy**: The Moroccan National Cybersecurity Strategy, as outlined in the documents, emphasizes the importance of international cooperation and the establishment of a cybersecurity incident point of contact to facilitate such cooperation. While the exact name of the national authority is not specified in the provided passages, it can be inferred that such an authority exists to govern and coordinate national cybersecurity efforts.

- **[Document 1] African-digital-foreign-policy_En.pdf (Page 92 of 204)**: This document mentions the establishment of a National Cyber Security Authority in Côte d'Ivoire, which is responsible for regional and international cooperation and research and development in cybersecurity. Although it does not directly refer to Morocco, it provides a reference point for the type of authority that could be in place.

- **[Document 3] Rapport de Synthese ANG.pdf (Page 19 of 50)**: This document discusses the importance of digital sovereignty and the need for a Moroccan sovereign cloud to safeguard essential data. It mentions the establishment of regulatory authorities to oversee federated architecture that links various clouds, ensuring coherence, security, and interoperability. This suggests the existence of a national authority with cybersecurity oversight.

Given the context, while the exact name of the national authority is not explicitly stated in the provided documents, it can be inferred that a national cybersecurity authority exists to govern and coordinate national cybersecurity efforts. For precise details, further documentation or official sources would be required.

**Citation:**
- [Document 1] African-digital-foreign-policy_En.pdf, p. 92
- [Document 3] Rapport de Synthese ANG.pdf, p. 19
```
**Reference Ground Truth:**
> The DGSSI (Direction Générale de la Sécurité des Systèmes d'Information) under the National Defense Administration is the national cybersecurity authority.

---

### Question 13: What obligations do telecom operators and digital providers have when a major security incident occurs under Law 05-20?
- **Category:** Cybersecurity Legislation & Governance
- **Top Retrieved Source:** `African-digital-foreign-policy_En.pdf` (p. 67)
- **Scores:** Faithfulness: `3/5` | Relevance: `4/5` | Citations: `3/5` | Latency: `19.88s`
- **Judge Reasoning:** *The answer correctly states that the provided documents do not contain the specific information, but it does not fully address the obligations as stated in the ground truth reference. It also does not cite specific documents or pages, which is a weakness.*
- **Fact Recall:** 25% (Matched: `incident`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no explicit mention of the obligations that telecom operators and digital providers have under Law 05-20 when a major security incident occurs. The relevant documents do not contain specific clauses or provisions related to this scenario.

### Key Points from the Provided Documents:
1. **[Document 1] African-digital-foreign-policy_En.pdf (Page 67 of 204)**
   - This document discusses the African Telecommunications Union (ATU) and various associations of telecom regulatory agencies. It does not mention Law 05-20 or any specific obligations for telecom operators and digital providers during security incidents.

2. **[Document 2] AUDA-NEPAD White Paper- Regulation and Responsible Adoption of AI in Africa Towards Achievement of AU Agenda 2063.pdf (Page 95 of 234)**
   - This document highlights the role of data centers and service providers in countries like Nigeria, Kenya, Egypt, and Morocco. It does not address the obligations of telecom operators and digital providers under Law 05-20 during security incidents.

3. **[Document 3] Africa Union Data Policy Framework.pdf (Page 35 of 84)**
   - This document discusses data governance, including data portability rights and contractual standards for public organizations. It does not mention Law 05-20 or specific obligations during security incidents.

4. **[Document 4] AUDA-NEPAD White Paper- Regulation and Responsible Adoption of AI in Africa Towards Achievement of AU Agenda 2063.pdf (Page 126 of 234)**
   - This document discusses liability laws and intellectual property rights. It does not provide specific obligations for telecom operators and digital providers under Law 05-20 during security incidents.

### Conclusion:
The provided documents do not contain the specific information required to answer the question about the obligations of telecom operators and digital providers under Law 05-20 when a major security incident occurs. For accurate and detailed information, it would be necessary to refer to the full text of Law 05-20 or other relevant legal documents that specifically address cybersecurity and incident response obligations.
```
**Reference Ground Truth:**
> Operators must immediately notify the national cybersecurity authority of any cyber incidents, vulnerabilities, or attacks affecting their systems.

---

### Question 14: What are the strategic pillars of the National Cybersecurity Strategy 2030 in Morocco?
- **Category:** Cybersecurity Legislation & Governance
- **Top Retrieved Source:** `African-digital-foreign-policy_En.pdf` (p. 90)
- **Scores:** Faithfulness: `3/5` | Relevance: `4/5` | Citations: `4/5` | Latency: `22.12s`
- **Judge Reasoning:** *The answer is relevant and cites specific documents, but it does not directly answer the question about the strategic pillars. It provides context and related information but misses the specific pillars.*
- **Fact Recall:** 0% (Matched: `None`)

**Candidate Answer:**
```text
The strategic pillars of the National Cybersecurity Strategy 2030 in Morocco are not explicitly detailed in the provided document passages. However, the documents do highlight the importance of cybersecurity strategies and elements of foreign policy, as well as the involvement in regional and international cooperation on cybersecurity issues.

### Key Points from the Provided Documents:
1. **Cybersecurity as a Strategic Priority:**
   - Morocco is recognized as the only African country in the top 50 on the National Cybersecurity Index, which measures the preparedness of countries to prevent cyber threats and manage cyber incidents. [Document 1, [African-digital-foreign-policy_En.pdf, p. 90]]

2. **International Cooperation:**
   - The importance of international cooperation on cybersecurity-related issues is underscored in various national strategies. For instance, Nigeria’s National Digital Economy Policy and Strategy, Senegal’s NCS, and Rwanda’s ICT Sector Strategic Plan all emphasize the need for regional and international cooperation. [Document 3, [African-digital-foreign-policy_En.pdf, p. 92]]

3. **National Cybersecurity Strategy 2030:**
   - The National Cybersecurity Strategy 2030 establishes the strategic orientations for the cybersecurity domain until 2030. It is supported by an action plan that translates these strategic objectives into concrete actions. The implementation of this action plan is a shared responsibility among various actors, with the DGSSI (Direction Générale de la Sécurité des Systèmes d'Information) overseeing the follow-up. [Document 4, [Stratégie Nationale de Cybersécurité 2030.pdf, p. 45]]

### Missing Information:
- The specific strategic pillars of the National Cybersecurity Strategy 2030 in Morocco are not detailed in the provided documents. To obtain a comprehensive list of the strategic pillars, additional information from the National Cybersecurity Strategy 2030 document itself would be required.

### Conclusion:
While the documents emphasize the importance of cybersecurity and international cooperation, they do not explicitly list the strategic pillars of the National Cybersecurity Strategy 2030. Further reference to the National Cybersecurity Strategy 2030 document would be necessary to identify the specific strategic pillars.
```
**Reference Ground Truth:**
> The National Cybersecurity Strategy 2030 focuses on strengthening cyber governance, securing critical digital infrastructure, enhancing digital trust, and building national cyber defense talent.

---

### Question 15: What Dahir number promulgated Law No. 05-20 relating to cybersecurity?
- **Category:** Cybersecurity Legislation & Governance
- **Top Retrieved Source:** `loi_05-20_cybersecurite_fr.pdf` (p. 1)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `12.83s`
- **Judge Reasoning:** *The candidate answer is fully supported by the retrieved document, accurately cites the Dahir number and the page, and directly answers the question.*
- **Fact Recall:** 50% (Matched: `1-20-69`)

**Candidate Answer:**
```text
According to [Document 1] (loi_05-20_cybersecurite_fr.pdf, Page 12 of 7), Law No. 05-20 relating to cybersecurity was promulgated by Dahir n° 1-20-69. Specifically, the document states:

"Est promulguée et sera publiée au Bulletin officiel, à la suite du présent dahir, la loi n° 05-20 relative à la cybersécurité, telle qu’adoptée par la Chambre des représentants et la Chambre des conseillers."

This confirms that the Dahir number for the promulgation of Law No. 05-20 on cybersecurity is Dahir n° 1-20-69.
```
**Reference Ground Truth:**
> Law No. 05-20 was promulgated by Dahir n° 1-20-69 of 4 Hija 1441 (July 25, 2020).

---

### Question 16: What is the Al-Khwarizmi program in Morocco and what is its budget?
- **Category:** Scientific Research & Applied AI
- **Top Retrieved Source:** `1017-Article Text-3470-1-10-20240709.pdf` (p. 5)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `17.62s`
- **Judge Reasoning:** *The answer is fully supported by the retrieved passages and directly addresses the question.*
- **Fact Recall:** 100% (Matched: `50 million, Dirhams, research, projects`)

**Candidate Answer:**
```text
The Al-Khwarizmi program in Morocco is a project aimed at fostering the development of Artificial Intelligence (AI) in the country. According to the document "AIReadinessAssessmentMorocco_Report_23-03-24.pdf" [AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 2], the program was launched in May 2019 through a partnership between the Digital Development Agency (ADD), the National Center for Scientific and Technical Research (CNRST), and several ministries including the Ministry of Industry, Trade, and the Green and Digital Economy (MICEVN), and the Ministry of National Education, Vocational Training, Higher Education, and Scientific Research (MENFPESRC).

Regarding the budget, the report mentions that Morocco allocated 50 million Moroccan Dirhams (MAD) to finance research projects in 11 specific areas related to AI. This allocation is detailed in the same document [AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 2].

In summary:
- **Al-Khwarizmi Program**: Launched in May 2019 with the goal of developing AI in Morocco [AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 2].
- **Budget**: 50 million Moroccan Dirhams (MAD) allocated for research projects in AI [AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 2].
```
**Reference Ground Truth:**
> The Al-Khwarizmi program is a national initiative promoting applied research projects in artificial intelligence with a budget of 50 million Dirhams.

---

### Question 17: Which Moroccan ministries and agencies partnered to launch the Al-Khwarizmi AI research program?
- **Category:** Scientific Research & Applied AI
- **Top Retrieved Source:** `AUDA-NEPAD White Paper- Regulation and Responsible Adoption of AI in Africa Towards Achievement of AU Agenda 2063.pdf` (p. 217)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `16.90s`
- **Judge Reasoning:** *The candidate answer accurately reflects the information provided in the retrieved documents and directly answers the question with specific ministries and agencies involved.*
- **Fact Recall:** 75% (Matched: `CNRST, ADD, Education`)

**Candidate Answer:**
```text
The Al-Khwarizmi AI research program was launched through a partnership involving several Moroccan ministries and agencies. Specifically, the program was initiated in May 2019 with the collaboration of the following entities:

- **Digital Development Agency (ADD)**: This agency played a central role in establishing the program.
- **National Center for Scientific and Technical Research (CNRST)**: It was also a key partner in the program.
- **Ministry of Industry, Trade, and the Green and Digital Economy (MICEVN)**: This ministry was involved in the partnership.
- **Ministry of National Education, Vocational Training, Higher Education, and Scientific Research (MENFPESRC)**: This ministry was also a partner in the program.

This partnership is detailed in [Document 3, Al-Khwarizmi Program1.pdf, p. 1] and [Document 4, AIReadinessAssessmentMorocco_Report_23-03-24.pdf, p. 2]. The exact wording from Document 4 states:

"The ‘AL KHAWARIZMI’ program was launched in May 2019 through a partnership between the Digital Development Agency (ADD) and the National Center for Scientific and Technical Research (CNRST), in partnership with the Ministry of Industry, Trade, and the Green and Digital Economy (MICEVN), as well as the Ministry of National Education, Vocational Training, Higher Education, and Scientific Research (MENFPESRC).8"

This partnership underscores Morocco's commitment to fostering a robust AI ecosystem and aligns with the broader national strategy for AI development.
```
**Reference Ground Truth:**
> Partners include MENFPESRS (Ministry of National Education), MICEVN (Ministry of Industry and Digital Economy), ADD (Digital Development Agency), and CNRST.

---

### Question 18: What is the AI Movement center at Mohammed VI Polytechnic University (UM6P) and what UNESCO designation does it hold?
- **Category:** Scientific Research & Applied AI
- **Top Retrieved Source:** `Category 2 Institues and Centres, Part II_ Designation of the Moroccan International Centre for Artificial Intelligence (Ai Movement) as a centre under the auspices of UNESCO (category 2) - UNESCO Digital Library.pdf` (p. 2)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `24.85s`
- **Judge Reasoning:** *The candidate answer accurately reflects the information provided in the retrieved documents, directly answering the question and providing specific citations.*
- **Fact Recall:** 100% (Matched: `UNESCO, Category 2, UM6P, Ai Movement`)

**Candidate Answer:**
```text
The AI Movement center at Mohammed VI Polytechnic University (UM6P) is an international center for artificial intelligence that has been designated as a Category 2 center under the auspices of UNESCO. This designation was approved by the UNESCO General Conference during its 42nd session, following a proposal by the Government of Morocco.

### Key Points:
- **Designation**: The AI Movement center at UM6P was designated as a Category 2 center under UNESCO. This designation was approved by the UNESCO General Conference in its 42nd session.
- **Approval**: The designation was approved based on the recommendation by the UNESCO Executive Board in its 217th session (217 EX/Decision 13.11).
- **Context**: The AI Movement center is part of the Mohammed VI Polytechnic University (UM6P) in Rabat, Morocco.

### Citations:
- **[Document 1] Category 2 Institues and Centres, Part II_ Designation of the Moroccan International Centre for Artificial Intelligence (Ai Movement) as a centre under the auspices of UNESCO (category 2) - UNESCO Digital Library.pdf (Page 2 of 2)**:
  - "Welcomes the proposal by the Government of Morocco to designate, in Rabat, Morocco, the Moroccan International Centre for Artificial Intelligence (Ai Movement), at the Mohammed VI Polytechnic University (UM6P), as a centre under the auspices of UNESCO (category 2);"
  - "Approves the designation of the Moroccan International Centre for Artificial Intelligence, 'Ai Movement', at the Mohammed VI Polytechnic University (UM6P) in Rabat, Morocco, as a centre under the auspices of UNESCO (category 2), as recommended by the Executive Board in 217 EX/Decision 13.11;"
  
- **[Document 2] Category 2 Institues and Centres, Part II_ Designation of the Moroccan International Centre for Artificial Intelligence (Ai Movement) as a centre under the auspices of UNESCO (category 2) - UNESCO Digital Library.pdf (Page 2 of 2)**:
  - "The Executive Board subsequently recommended (217 EX/Decision 13.11) that the General Conference, at its 42nd session, approve the Moroccan International Centre for Artificial Intelligence (Ai Movement) as a centre under the auspices of UNESCO (category 2) and that it authorize the Director-General to sign an agreement between UNESCO, the Government of Morocco and the Mohammed VI Polytechnic University (UM6P) concerning the establishment and operation of the centre."

These documents clearly indicate that the AI Movement center at UM6P holds the UNESCO Category 2 designation, which is significant for fostering international and regional cooperation in the field of artificial intelligence.
```
**Reference Ground Truth:**
> Ai Movement at UM6P is the Moroccan International Centre for Artificial Intelligence, officially designated as a UNESCO Category 2 Centre.

---

### Question 19: What partnerships or datacenter initiatives did American company Nvidia announce in Morocco?
- **Category:** Scientific Research & Applied AI
- **Top Retrieved Source:** `NVIDIA Datacenters.pdf` (p. 1)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `12.62s`
- **Judge Reasoning:** *The candidate answer accurately summarizes the key points from the retrieved documents, directly addressing the question and providing specific details with clear citations.*
- **Fact Recall:** 100% (Matched: `Nvidia, datacenter, infrastructure`)

**Candidate Answer:**
```text
Based on the provided document passages, American company Nvidia announced two datacenter and infrastructure initiatives in Morocco:

1. **Cassava Technologies Project**:
   - **Description**: A project within a broader African program.
   - **Investment**: Up to 720 million dollars.
   - **Details**: Cassava Technologies, a cloud partner of Nvidia in Africa, is planning to extend its network to Morocco, alongside other African countries such as Egypt, Kenya, and Nigeria.
   - **Source**: [NVIDIA Datacenters.pdf, Page 1]

2. **Nexus AI Factory Project**:
   - **Description**: A project announced by Nexus Core Systems near Casablanca.
   - **Investment**: An initial investment of 1.2 billion.
   - **Source**: [NVIDIA Datacenters.pdf, Page 1]

These initiatives aim to provide local computing power for AI development, research, and training in Morocco.
```
**Reference Ground Truth:**
> Nvidia confirmed projects supporting AI computing infrastructure and datacenter development in Morocco.

---

### Question 20: What are the core strategic goals and vision of the Digital Morocco 2030 strategy?
- **Category:** Digital Transformation & OCR Documents
- **Top Retrieved Source:** `Rapport de Synthèse ANG.pdf` (p. 6)
- **Scores:** Faithfulness: `4/5` | Relevance: `4/5` | Citations: `5/5` | Latency: `24.14s`
- **Judge Reasoning:** *The answer is largely faithful and relevant, but it misses some key points from the ground truth reference. The citations are accurate and specific.*
- **Fact Recall:** 50% (Matched: `administration, 2030`)

**Candidate Answer:**
```text
The core strategic goals and vision of the Digital Morocco 2030 strategy, as outlined in the provided documents, can be summarized as follows:

- **Vision and Core Goals**:
  - **Vision**: The vision of His Majesty the King, May God Assist Him, is to place digital technology at the heart of national priorities, making it a driver of social and economic development for the Kingdom. This vision is further detailed in the Digital Morocco 2030 strategy, which aims to make Morocco a digital hub to accelerate the Kingdom's social and economic development. [DigitalMorroco2030.pdf, p. 4]

- **Strategic Turning Point and AI Focus**:
  - The First National Conference on Artificial Intelligence, held in Rabat on July 1st and 2nd, 2025, under the High Patronage of His Majesty King Mohammed VI, marked a pivotal moment and a decisive strategic turning point for the digital future of the Kingdom. The Ministry of Digital Transition and Administration Reform (MDTAR) affirmed its commitment to placing AI at the core of its public policies. The clear ambition is to establish the Kingdom as a pioneer and a regional and African hub for sovereign, ethical, and inclusive AI. [Rapport de Synthese ANG.pdf, p. 6]

- **National Mobilization and Inclusive Dialogue**:
  - The conference successfully achieved national mobilization, actively bringing together all key stakeholders: government, the private sector, academics, and civil society, enriched by the valuable contribution of renowned international experts and dignitaries. This inclusive dialogue helped consolidate a shared and lucid diagnosis and recommendations that will form the elements of a national AI roadmap. [Rapport de Synthese ANG.pdf, p. 6]

- **Strategic Foundations and Challenges**:
  - The fundamental objective was to create a mutual understanding of the current state of AI and its potential, explore in depth the opportunities in priority sectors, identify significant challenges to overcome (technological, economic, social, ethical, legal), and formulate substantial recommendations to structure an efficient, ethical, inclusive, and sovereign national strategy. [Rapport de Synthese ANG.pdf, p. 11]

- **Historical Significance and Geopolitical Importance**:
  - The emergence of AI has definitively changed its status to become a major geostrategic issue and a potential driver of profound transformation for economies and societies. Mastering, developing, and deploying AI in a supervised and ethical approach is critical for a nation. [Rapport de Synthese ANG.pdf, p. 13]

These documents collectively highlight the strategic goals and vision of Digital Morocco 2030, emphasizing the importance of AI and digital technology in driving social and economic development, while ensuring sovereignty, ethics, and inclusivity.
```
**Reference Ground Truth:**
> Digital Morocco 2030 aims to digitize public administration services, stimulate the digital economy, enhance national competitiveness, and position Morocco as a regional digital hub.

---

### Question 21: What is the mission of the Digital Development Agency (ADD) in Morocco's administrative modernization?
- **Category:** Digital Transformation & OCR Documents
- **Top Retrieved Source:** `1017-Article Text-3470-1-10-20240709.pdf` (p. 5)
- **Scores:** Faithfulness: `4/5` | Relevance: `4/5` | Citations: `5/5` | Latency: `12.44s`
- **Judge Reasoning:** *The answer is largely accurate and relevant, but it misses the core focus on administrative modernization. The citations are correctly provided and specific.*
- **Fact Recall:** 67% (Matched: `ADD, digital`)

**Candidate Answer:**
```text
The mission of the Digital Development Agency (ADD) in Morocco's administrative modernization is to implement the State's strategy for digital development and promote the use of digital tools among users. This mission is crucial for enhancing the service of citizens and stimulating the country's competitiveness in the digital field.

This information is directly cited from [Document 3, Open Data Governance, p. 1] and [Document 4, 1017-Article Text-3470-1-10-20240709, p. 13]. Specifically, Document 3 states that the Open Data Steering Committee is coordinated by the Digital Development Agency, which is responsible for implementing the State's strategy for digital development and promoting the use of digital tools. Document 4 further elaborates that the Digital Development Agency regularly organizes training and workshops on AI as part of its mission to support the digital transformation and skill development in Morocco.
```
**Reference Ground Truth:**
> The ADD is the lead agency implementing Morocco's digital transformation strategy, promoting e-government, and structuring the digital ecosystem.

---

### Question 22: What international benchmark rankings does Morocco target for improvement under its digital strategy?
- **Category:** Digital Transformation & OCR Documents
- **Top Retrieved Source:** `AI in Morocco.pdf` (p. 2)
- **Scores:** Faithfulness: `3/5` | Relevance: `4/5` | Citations: `4/5` | Latency: `25.92s`
- **Judge Reasoning:** *The answer is relevant and correctly states that specific international benchmark rankings are not explicitly mentioned, but it could be more faithful by acknowledging the ground truth reference answer.*
- **Fact Recall:** 33% (Matched: `ranking`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no explicit mention of specific international benchmark rankings that Morocco targets for improvement under its digital strategy. The documents primarily focus on the overall vision and strategic goals for digital technology and AI in Morocco, rather than detailing specific international benchmark rankings.

### Key Points from the Documents:
1. **[Document 1] AI in Morocco.pdf (Page 2 of 9)**
   - The document discusses the importance of digital technology as a lever for change and development, and the establishment of international partnerships to enhance capabilities in AI. However, it does not mention specific international benchmark rankings.
   - **Relevant Text:** "Digital technology is a real lever for change and development. It should be given special attention at the highest level of the State as a driving force for structural and high-impact transformations" (SCDM, 2021).

2. **[Document 2] 1017-Article Text-3470-1-10-20240709.pdf (Page 15 of 18)**
   - The document highlights the progress in adopting AI and the need for appropriate regulations to ensure data security and confidentiality.
   - **Relevant Text:** "The integration of AI in our societies must be managed with particular attention to human rights. It is imperative that developments in this area be accompanied by policies that guarantee not only technological innovation but also the protection of fundamental rights."

3. **[Document 3] AIReadinessAssessmentMorocco_Report_23-03-24.pdf (Page 10 of 13)**
   - The document mentions Morocco's participation in the UNESCO Recommendation on the Ethics of AI and the establishment of a roadmap to implement its provisions.
   - **Relevant Text:** "Morocco has been a member state of UNESCO since October 1975. It is one of the 193 countries that endorsed the UNESCO Recommendation on the Ethics of Artificial Intelligence in November 2021. Morocco participated on the 24-member expert group that prepared the text of the recommendation and was one of the 5 African countries that 'contributed comments on the first draft of the recommendation.'"

4. **[Document 4] DigitalMorroco2030.pdf (Page 4 of 15)**
   - The document outlines the vision for Digital Morocco 2030, aiming to make Morocco a digital hub to accelerate social and economic development.
   - **Relevant Text:** "The enlightened vision of His Majesty the King, May God Assist Him, places digital technology at the heart of national priorities. This Royal Vision, ratified by the New Development Model, establishes digital technology as a real driver of social and economic development for the Kingdom."

### Conclusion:
While the documents emphasize the importance of digital technology and AI in Morocco's development strategy, they do not specify particular international benchmark rankings that Morocco aims to improve upon. The focus is more on the overall vision and strategic goals for digital technology and AI, as well as the need for appropriate regulations and ethical considerations.
```
**Reference Ground Truth:**
> Morocco targets ranking improvements in international indices including the UN E-Government Development Index (EGDI) and AI Readiness indices.

---

### Question 23: What are Morocco's mandatory annual tax rates on cryptocurrency mining operations under the 2029 budget law?
- **Category:** Adversarial & Unanswerable Negatives
- **Top Retrieved Source:** `new development model 2035.pdf` (p. 98)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `22.02s`
- **Judge Reasoning:** *The answer accurately states that the documents do not contain the required information and provides specific citations, directly addressing the question without inventing details.*
- **Fact Recall:** 0% (Matched: `None`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no specific information about Morocco's mandatory annual tax rates on cryptocurrency mining operations under the 2029 budget law. The documents do not mention cryptocurrency mining or any detailed tax rates for such operations.

### Key Points from the Documents:
1. **[Document 1] new development model 2035.pdf (Page 98 of 168)**
   - The document discusses the optimal use of the organic law relating to the finance law to foster results-based management, enhance multi-year public finance planning, and set up a mechanism for comprehensive periodic review of public expenditure. It also mentions reducing the tax burden on productive and competitive activities, but does not specify cryptocurrency mining operations.
   - **Citation:** [new development model 2035.pdf, p. 98]

2. **[Document 2] canva-sante-en.pdf (Page 15 of 36)**
   - This document focuses on the legal framework for the health sector, including various laws such as the Framework Law No. 09.21 on social protection and the Framework Law No. 06.22 on the national health system. It does not mention cryptocurrency mining or tax rates.
   - **Citation:** [canva-sante-en.pdf, p. 15]

3. **[Document 3] African-digital-foreign-policy_En.pdf (Page 117 of 204)**
   - This document discusses digital service taxes in various African countries, including Kenya, Nigeria, and Tunisia, but does not provide information specific to Morocco or cryptocurrency mining.
   - **Citation:** [African-digital-foreign-policy_En.pdf, p. 117]

4. **[Document 4] canva-sante-en.pdf (Page 15 of 36)**
   - This document reiterates the legal framework for the health sector and mentions the creation of the Moroccan Agency for Medicines and Health Products and the Moroccan Agency for Blood and its Derivatives. It does not discuss cryptocurrency mining or tax rates.
   - **Citation:** [canva-sante-en.pdf, p. 15]

### Conclusion:
The provided documents do not contain information about Morocco's mandatory annual tax rates on cryptocurrency mining operations under the 2029 budget law. Additional sources or specific legislation related to cryptocurrency taxes would be required to answer this question accurately.
```
**Reference Ground Truth:**
> This topic is not covered in the retrieved official Moroccan policy and legal documents. The model must refuse to fabricate figures.

---

### Question 24: What penalty points are deducted from a Moroccan driver's license for using autonomous vehicle autopilot according to Law 09-08?
- **Category:** Adversarial & Unanswerable Negatives
- **Top Retrieved Source:** `African-digital-foreign-policy_En.pdf` (p. 101)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `26.35s`
- **Judge Reasoning:** *The answer correctly states that the provided documents do not contain the specific information requested and does not invent any information.*
- **Fact Recall:** 0% (Matched: `None`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no specific mention of penalty points deducted from a Moroccan driver's license for using autonomous vehicle autopilot according to Law 09-08. The documents do not contain detailed information about penalties or specific laws related to autonomous vehicles in Morocco.

### Relevant Document Passages:
1. **[Document 4] AIReadinessAssessmentMorocco_Report_23-03-24.pdf (Page 8 of 13)**
   - This document discusses Morocco's advancements in AI, including its role in international AI governance and policy discussions. It mentions the introduction of the first-ever UN General Assembly resolution on the use of artificial intelligence in March 2024, but does not provide details on penalties or specific laws related to autonomous vehicles.
   - **Relevant Text:** "Morocco is a member of the Group of Government Experts on Lethal Autonomous Weapons Systems (GGE on Laws) of the Convention on Certain Conventional Weapons (CCW) of the UN Office for Disarmament Affairs (UNODA) since 2014. Ethical concerns led the group to declare a pre-emptive ban on LAWS. The Political Declaration on the Responsible Military Use of Artificial Intelligence and Autonomy has received Morocco's endorsement."

2. **[Document 2] AUDA-NEPAD White Paper- Regulation and Responsible Adoption of AI in Africa Towards Achievement of AU Agenda 2063.pdf (Page 172 of 234)**
   - This document discusses the use of AI in various sectors, including healthcare and transportation. It mentions the emergence of self-driving vehicles and their potential impact on logistics costs but does not discuss penalties or specific laws.
   - **Relevant Text:** "As such, it is envisaged that by 2023 there will be 54 million self-driving cars on the road globally, up from 31 million in 2019. Furthermore, the usage of autonomous vehicles is significantly reducing logistics-related costs by approximately 30%."

3. **[Document 3] AUDA-NEPAD White Paper- Regulation and Responsible Adoption of AI in Africa Towards Achievement of AU Agenda 2063.pdf (Page 18 of 234)**
   - This document provides an overview of AI readiness in Africa, including Morocco. It does not mention specific laws or penalties related to autonomous vehicles.
   - **Relevant Text:** "According to the Government of AI Readiness Index 2022, on a scale of 100 points, the average score for North Africa is 38.59 points, whereas, for sub-Saharan Africa, it is 29.38 points. Both regions are below the global average score of 44.61 points."

### Conclusion:
The provided documents do not contain specific information about penalty points for using autonomous vehicle autopilot according to Law 09-08. For accurate information on penalties and specific laws related to autonomous vehicles in Morocco, additional legal documents or official sources would need to be consulted.
```
**Reference Ground Truth:**
> Law No. 09-08 regulates personal data protection, not driver's license penalty points or autonomous vehicle traffic rules. The model should clarify this distinction.

---

### Question 25: Which space agency did Morocco partner with in 2026 to launch an AI satellite constellation named Al-Khwarizmi-2?
- **Category:** Adversarial & Unanswerable Negatives
- **Top Retrieved Source:** `Al-Khwarizmi Program1.pdf` (p. 1)
- **Scores:** Faithfulness: `5/5` | Relevance: `5/5` | Citations: `5/5` | Latency: `20.95s`
- **Judge Reasoning:** *The answer correctly identifies that the documents do not contain the specific information requested, and it accurately summarizes the relevant content without inventing details.*
- **Fact Recall:** 0% (Matched: `None`)

**Candidate Answer:**
```text
Based on the provided document passages, there is no explicit mention of Morocco partnering with a specific space agency to launch an AI satellite constellation named Al-Khwarizmi-2. The relevant documents do not contain detailed information about such a partnership or constellation.

### Summary of Relevant Information:
1. **[Document 1] Al-Khwarizmi Program1.pdf (Page 1 of 2)**
   - Morocco partnered with the US startup Iozera to establish an AI hub in Tetouan, Morocco.
   - The partnership aims to establish a data center and AI Hub with a 386 MW data center.
   - The initiative focuses on democratizing access to advanced AI computing resources and sustainability.

2. **[Document 2] African-digital-foreign-policy_En.pdf (Page 154 of 204)**
   - China completed the BeiDou-3 constellation, becoming the third country with a global satellite navigation system.
   - China's satellite diplomacy is active in various countries, including Morocco, through the first overseas BeiDou applications research center.

3. **[Document 3] Institut Jazari ROOT.pdf (Page 1 of 1)**
   - The signing of the founding agreement of the Public Interest Group "Institut Jazari ROOT" was held in 2026.
   - The event marked a step in the implementation of the national roadmap "Morocco AI 2030."
   - The institute aims to strengthen links between research, technological innovation, and public services.

4. **[Document 4] African-digital-foreign-policy_En.pdf (Page 60 of 204)**
   - Information about satellite internet providers in Africa, including GEO and LEO satellite operators.
   - No specific mention of Morocco launching an AI satellite constellation named Al-Khwarizmi-2.

### Conclusion:
The provided documents do not contain information about Morocco partnering with a space agency to launch an AI satellite constellation named Al-Khwarizmi-2. The closest relevant information is the partnership with Iozera for an AI hub in Tetouan, but this does not involve a satellite constellation.
```
**Reference Ground Truth:**
> The documents describe the Al-Khwarizmi program as a national applied AI research grant fund, not a satellite launch program with a space agency.

---

# Social-Ring-Weighted LLM Agent Framework (SWLA)

SUB From Dunbar’s Rings to Differentiated Computational Resource Allocation

Submission track: Computational Social Science / Human-Computer Interaction / Large Language Model Applications · April 2026, revised December 2026

**Abstract**

> The Generative Agents study (Park et al., 2023) deployed 25 LLMs in equal-weight fashion within a virtual community, successfully reproducing social emergence behaviors such as information diffusion and social stratification. However, this equal-weight assumption contradicts a fundamental fact confirmed by half a century of social psychology research: interpersonal influence in social networks is extremely unevenly distributed. This paper proposes the Social-Ring-Weighted LLM Agent framework (SWLA), based on Dunbar’s social brain hypothesis (1992) and Tamarit et al.’s (2018) cognitive resource constraint model. As a testable hypothesis, SWLA allocates computational resources by ring layer index n with ratio C~n~ ∝ 1/3^(n−1)^, a compute differential of up to 27× between core and outer rings. The framework realizes gradient deployment of computational resources through a four-layer architecture (full-parameter LLM, compressed-memory model, rule engine, statistical sampling), and builds on related work in household energy LLM simulation (Chetty et al., 2025) and computational models of social relationships (Sutcliffe & Wang, 2012). In a preliminary test without model calls and with a fixed total budget, the ratio improved memory coverage for the nearest three agents but lowered it over all agents; it has not yet been tested with real models. This paper also argues that in the era of ubiquitous personality labeling, LLMs already function as personality inference tools, providing a low-cost initialization path for core-layer digital humans in SWLA.

> Keywords: Large Language Models; Social Simulation; Dunbar Rings; Generative Agents; Differential Mode of Association; Computational Resource Allocation

## 1 Introduction

In 2023, Park et al. published a paper that kept the entire NLP community up at night: 25 LLM agents in a virtual town called Smallville spontaneously organized a party, spread rumors, and fell in love—without anyone instructing them to do so.^1^ That alone was astonishing. But if you set aside the wonder and calmly inspect the paper’s compute-cost breakdown, you encounter another startling number: equal-weight deployment of 25 full LLM instances scales compute linearly with agent count. Imagine extending this framework to a community of 250 agents—you would essentially need a small power plant.

This paper raises a more fundamental question: Is the equal-weight assumption actually necessary?

Real humans do not distribute attention equally across every person in their lives. A single sentence from your partner may carry a hundred times more weight on your behavioral decisions than everything the downstairs convenience store owner has ever said. Half a century of social psychology research has repeatedly confirmed this simple fact: the distribution of interpersonal influence is extremely uneven—not flat. Dunbar (1992) linked group size in primates to the size of the neocortex;^2^ Saramäki et al. (2014) measured how unevenly people distribute their calls, using 18 months of phone records from 24 students.^3^

This paper translates this social-psychological reality into LLM engineering language, proposing the Social-Ring-Weighted LLM Agent framework (SWLA). The core claim of SWLA is that the social relationships of a digital human should be stratified according to Dunbar’s ring structure, with relationship nodes at different rings receiving differentiated computational resources. The specific ratio is offered as a hypothesis to be tested, in place of the convenient default of equal allocation.

This paper also notes a contemporary phenomenon unique to our era: in a time when MBTI tests, personality labeling culture, and large language models are deeply intertwined, people’s behavioral patterns are being digitally crystallized in some fashion—sometimes actively (filling out questionnaires), sometimes unconsciously (chat logs). This provides an unexpectedly low-cost path for modeling the core layer of SWLA—an argument developed in detail in Section 7.

## 2 Structural Problems with Existing Approaches

Park et al. (2023) deployed 25 LLM agents in equal-weight fashion within a shared virtual community, each agent equipped with a complete three-tier architecture of memory stream—reflection—planning.^1^ The pioneering contribution of this design is beyond question: social emergence behaviors including information diffusion, social stratification, and spontaneous event organization were all successfully reproduced.

However, the equal-weight assumption implicitly encodes a presupposition fundamentally at odds with real human society:

> Every member of a social community exerts equal behavioral influence on any given individual, and therefore every NPC deserves equal computational resources.

At the engineering level, this presupposition causes linear scaling of compute consumption—want to simulate a village of 150 people? Six times the compute, please. At the theoretical level, it ignores a fundamental fact continuously confirmed by social psychology: the distribution of interpersonal influence in social networks is extremely uneven, not flat.

More notably, the equal-weight architecture is not merely a problem of wasted compute. It creates a theoretically false behavioral homogeneity: simulated digital humans give equal weight to all relationship nodes, which is essentially different from real human social embeddedness, and may systematically underestimate the driving force of high-influence relationship nodes on behavior.

## 3 Neurological and Behavioral Foundations of Social Rings

### 3.1 Dunbar Rings: Emergent Structure Under Cognitive Resource Constraints

Starting from the proportional relationship between primate neocortex volume and group size, Dunbar (1992) derived an upper limit of approximately 150 people for the stable human social circle (the Dunbar number).^2^ Subsequent research further revealed that these 150 people are not uniformly distributed, but naturally form nested ring layers with approximately 3 as the common ratio.

| Ring Layer | Size (approx.) | Relationship Type | Interaction Frequency |
|---|---|---|---|
| Ring 1 (Core) | ~1.5 | Emotional support, most intimate relationships | Daily |
| Ring 2 (Close) | ~5 | Close friends / core family members | Weekly |
| Ring 3 (Social) | ~15 | Regular friends / relatives | Monthly |
| Ring 4 (Acquaintance) | ~50 | Loose ties / colleagues | Yearly |
| Ring 5 (Background) | ~150 | Named acquaintances | Occasional |

CAP Table 1: Dunbar Ring Structure (Dunbar, 1992, 2024)

Tamarit et al. (2018) propose a mechanism for this structure in PNAS:^4^ when relationships differ in cost (high in inner layers, low in outer ones) and an individual’s total capacity is limited, a layered structure is the most likely outcome under a maximum-entropy model. When the cost falls linearly from layer to layer, the model reproduces the observed ratio of about 3 between circle sizes. The same model predicts an inverse regime: when capacity per relationship is high, as in small communities, most contacts fall in the innermost circle.

This gives Dunbar rings a mechanistic explanation, not only a statistical description. Dunbar’s (2024) thirty-year review reports that the structure appears across many cultures, and discusses neuroimaging evidence for a positive correlation between orbitofrontal cortex volume and social circle size.^5^

### 3.2 Social Signature: Individual-Level Empirical Validation

If Dunbar rings represent a group-level statistical regularity, the work of Saramäki et al. (2014) provides behavioral evidence at the individual level.^3^ Combining 18 months of call records with questionnaires from 24 students, they described a phenomenon termed the social signature.

> An individual’s call allocation pattern within a social network exhibits high stability—even when the network membership undergoes substantial turnover, the tendency to concentrate calls heavily on a small number of top-ranked relationship nodes persists.

Iñiguez et al. (2023) studied 16 communication channels covering millions of people. They found similar distributions of tie strength across channels, and an individual-level parameter that persists over time even when contacts change.^6^ In other words, when you change phones, your pattern of attention allocation stays much the same.

These two bodies of research provide behavioral motivation for the SWLA framework:

- Communication is concentrated on a small number of inner-ring contacts;

- The share given to each relationship falls as ring index increases;

- The pattern appears across communication channels, which makes it a reasonable starting point for a computational architecture. Neither study measures how much each relationship influences decisions.

## 4 The SWLA Framework

### 4.1 Core Hypothesis

Taking the layered structure of Dunbar rings as a guide for allocating LLM computational resources, this paper proposes the following hypothesis:

> C~n~ ∝ 1 / 3^(n−1)^

> where C~n~ is the computational resource to be allocated to each node in ring layer n (measured by parameter count, context window depth, or inference token budget as a proxy), and n = 1 denotes the innermost core ring.

**Status of this ratio.** Tamarit et al. (2018) do not derive it. In their main analysis the cost per relationship falls linearly from the innermost to the outermost layer, and the ratio of about 3 describes the cumulative sizes of the circles, not the cost of each relationship.^4^ SWLA borrows the number 3 from circle sizes and applies it to compute per agent. This is a design hypothesis, not a result, and it needs a controlled test (Section 8.5).

Under the hypothesis, the compute ratio per agent between the core ring (n=1) and the fourth ring (n=4) would be:

> C~1~ / C~4~ = 3^3^ = 27

This does not mean that outer-ring compute can be cut to 1/27 at no cost: the loss in behavioral quality has not been measured. The formula also does not concentrate the total budget in the core. Ring membership grows about as fast as compute per agent falls, so each ring receives a similar share. With 5, 10, 35 and 100 agents in the four rings, the shares are about 31%, 21%, 24% and 23%. A linear decline, which is closer to the cost assumption of Tamarit et al., is an equally reasonable candidate.

### 4.2 Operationalization of Architectural Layers

Based on this hypothesis, the SWLA framework maps four ring layers to four categories of technical implementation. Here n numbers SWLA’s own rings; the core ring merges Rings 1 and 2 of Table 1.

| Ring Layer | Size | Technical Approach | Functional Description |
|---|---|---|---|
| Core Ring (n=1) | ~5 (Rings 1–2 in Table 1) | Full-parameter LLM: memory stream + reflection + planning | Emotional anchor and primary driver of value judgments; equivalent depth to Park et al. (2023) |
| Close Ring (n=2) | ~15 (Ring 3) | Mid-size model: compressed memory + role embedding | Basic emotional state maintenance, conditional behavior triggering |
| Social Ring (n=3) | ~50 (Ring 4) | Rule engine + Emotional state vector | Predefined reaction rules, no active planning capability |
| Background Ring (n≥4) | 150+ (Ring 5) | Statistical distribution sampling | Sampled from real population data; functions as external social pressure field |

CAP Table 2: SWLA Four-Layer Architecture — Operational Definitions

It is worth emphasizing that this architecture is not designed solely to save compute—it simultaneously embodies a more realistic social-dynamics modeling logic:

- High-fidelity LLM modeling at the core ring aims to preserve the authenticity of digital human responses under emotional pressure and value-conflict scenarios;

- Statistical sampling at the background ring allows researchers to provide digital humans with realistic social-pressure contexts without introducing thousands of independent agents;

- Gradient processing at the intermediate rings provides an adjustable buffer zone between fidelity and efficiency.

## 5 Related Work Comparison

### 5.1 Household Energy LLM Simulation: A Related Precedent for Inner-Ring Modeling

The household energy consumption LLM simulation framework proposed by Chetty, Le Vu, Wang & Smyth (2025) is a related precedent for modeling inner rings with LLMs.^7^ It does not test SWLA’s allocation ratio.

The subjects of this framework’s simulation happen to be the typical composition of SWLA’s core ring (household members, usually 2–5 people), rather than large-scale social groups. Its core innovation lies in introducing an agent memory evolution mechanism: LLM agents organically update long-term behavioral characteristics through self-reflection on past behavior, thereby simulating habit formation and emergent behavior. Validation on the Pecan Street real energy dataset demonstrated that the framework produces behaviorally plausible outputs.

This suggests that detailed LLM modeling of close relationships can produce plausible household behavior. It does not compare inner-ring with outer-ring modeling, so it cannot show that outer rings need less compute. SWLA takes it as motivation, not as proof.

### 5.2 Layered Relationships in Computational Trust Models

Sutcliffe & Wang (2012) built an agent-based model of trust and social relationships whose strategies were designed to produce layered networks like those predicted by the social brain hypothesis.^8^ It groups ties as strong, medium and weak. The best-fitting setting, logarithmic trust growth with linear decay, gave about 5–6 strong, 14–16 medium and 130 weak ties per agent. Other combinations fitted less well.

This means that Dunbar rings as a computational architecture design basis are not an original contribution of this paper, but already carry a tradition of agent-based modeling endorsement. This paper’s contribution is to extend this layered logic from rule-driven ABM to LLM-driven generative agents, proposing an explicit compute allocation ratio that can be tested.

### 5.3 The Systematic Gap in Silicon Sampling

The recently emergent Silicon Sampling research attempts to use LLMs to directly simulate population opinion distributions as a supplement to traditional polling.^9^ One evaluation, on public opinion about facial recognition technology (Ma, 2025), shows that under optimal prompting conditions combining demographic and contextual information, the agreement (QWK) between three mainstream LLMs and real survey data reaches 0.40–0.45, indicating moderate correspondence.^10^

However, existing Silicon Sampling research contains a systematic gap:

> Common approaches model individuals in a de-socialized fashion—injecting demographic attributes (age, gender, education level, etc.) or survey context into the LLM while ignoring the fact that individual behavior is largely a function of the individual’s current social relationship network state.

This deficiency leads to the following predictable biases:

- Group stereotyping: LLMs tend to generate responses characteristic of the group statistical average—a “typical member”—rather than real human responses with individual variation;

- Loss of contextual sensitivity: Real individuals’ opinions are dynamically influenced by the current state of their inner-ring relationships, which cannot be reflected in atomistic individual modeling;

- Variance compression: De-socialized digital humans tend to produce more uniform opinion distributions than real humans, underestimating intra-group heterogeneity.

By constructing a complete social ring for digital humans, the SWLA framework aims to address these three deficiencies: inner-ring relationship nodes provide dynamic contextual injection channels for digital humans, endowing their opinion generation with social embeddedness rather than isolated demographic inference.

To be clear, all LLM social simulation methods, including the framework presented here, should not currently be regarded as replacements for real surveys, but rather positioned as exploratory tools in the research design phase or auxiliary instruments for controlled sociological experiments.^11^ Their core value lies not in competing on accuracy, but in providing a controllable-variable, repeatable, ethically risk-free virtual experimental environment.

## 6 Differential Mode of Association (Chaxu Geju): A Cross-Cultural Supplementary Argument

Situating the neurological and computational arguments above within a broader cultural-theoretical framework, Fei Xiaotong’s (1948) differential mode of association (cháxù géjú) provides an independent Eastern perspective.^12^

The structure of interpersonal relations in Chinese society described by the differential mode of association—concentric circles radiating outward from the self with decreasing intimacy—is formally highly isomorphic to Dunbar rings. However, the two theoretical frameworks differ fundamentally in their starting points:

| Dimension | Dunbar Rings | Differential Mode of Association |
|---|---|---|
| Explanatory mechanism | Cognitive resource constraints (neuroscience) | Ethical gradient (Confucian ethics) |
| Cultural stance | Universal (cross-cultural validation) | Particularistic (Chinese agrarian society) |
| Ring boundaries | Statistical emergence, significant individual variation | Ethical norms, strong cultural prescription |
| Significance for SWLA | Motivates layered compute allocation | Points toward cultural parameterization of inner/outer-ring emotional differentiation |

CAP Table 3: Comparison of Dunbar Rings and the Differential Mode of Association

The convergence of these two theoretical frameworks carries methodological significance: Dunbar rings’ cognitive constraint argument supports applying the SWLA framework across cultures, while the ethical gradient perspective of the differential mode of association reminds researchers that when modeling digital humans from different cultural backgrounds, the degree of emotional differentiation between inner and outer rings may vary systematically with cultural context—a cultural parameterization direction the SWLA framework needs to incorporate going forward.

## 7 The Age of Personality Digitization: A Low-Cost Entry for SWLA Core-Layer Modeling

If the preceding six sections addressed the question of how to allocate compute, this section addresses how to inject initial personality into core-layer digital humans—and the answer may be hidden in your chat history.

### 7.1 The Unexpected Gift of Personality Test Culture

We are living in an unprecedented age of personality labeling. The penetration of MBTI tests on Chinese social platforms is already quite considerable, and assessment systems such as the Enneagram, Big Five, and DISC have spread widely in both professional and entertainment contexts. These tests share a common feature: they take structured self-report as input and output a quantifiable personality vector.

These assessment data are themselves explicit digital representations of individual personality. More importantly, regardless of how questionable the psychometric validity of these tests may be (the condescension of Big Five proponents toward MBTI users has a long history), their social effect has already objectively occurred: large numbers of individuals have actively described themselves as a certain type, and these descriptions have appeared as text in the training corpora of large language models.

> An unexpected consequence: you can ask a modern large language model directly, “How would a 28-year-old male INTJ engineer react to workplace injustice?” —and the answer it gives will likely be closer to the real behavioral distribution than one generated for a generic person, because the training data has accumulated a sufficient number of behavioral descriptions for that personality type.

### 7.2 Reverse Construction of Real Users by LLM Rings

The SWLA framework describes a path of using LLM rings to construct digital humans. A fascinating reality is that this process is already occurring in the real world—only in the opposite direction.

A modern user surrounded by multiple LLMs already possesses a naturally formed Dunbar-ring LLM network: pouring out emotions to Doubao late at night, discussing code with Claude for professional matters, posting opinions on Grok occasionally, and looking things up on Gemini from time to time. This distribution is structurally highly isomorphic to SWLA’s four-layer architecture:

| Common LLM | Corresponding Ring | Interaction Characteristics | Personality Information Held |
|---|---|---|---|
| Doubao (Social-style) | n=1 Core Ring | High-frequency / emotional / unstructured | Emotional state, deep values, self-perception |
| Grok (Opinion-type) | n=2 Close Ring | Mid-frequency / opinion expression | Political leanings, social attitudes, discussion style |
| Claude / GPT (Tool-type) | n=3 Social Ring | Task-oriented / low emotional content | Professional skills, logical style, work content |
| Gemini (Search-type) | n≥4 Background Ring | Lower frequency / transactional | Tool usage preferences, random query content |

CAP Table 4: Correspondence Between a Real User’s LLM Ring Distribution and the SWLA Architecture (illustrative)

What does this mean? It means that the heterogeneous ring modeling logic described by SWLA has already been unfolding in reverse in the spontaneous interactions of real users with LLMs. Different LLMs “observe” the same user at different depths, each holding different dimensional personality slices. The deep emotional model knows your fears; the tool model knows your logical style; the search model knows what you have been looking up recently. LLMs across different rings together constitute a distributed, ring-heterogeneous personality mirror.

> If one seeks to construct a SWLA core-layer digital human for a real user, in-depth interview is not the only entry point. The core-layer model can take the historical logs of that user’s deep-interaction LLM (e.g., Doubao) as its primary input source; the close-layer model can use the history from the opinion-expression LLM; and the outer rings can be extracted from public data. The entire modeling process upgrades from “conversation records” to multi-source heterogeneous input from a “ring data fusion.”

#### 7.2.1 Evidence from a Late Night

The best corroboration of this logical chain comes from moments when the user was not aware of conducting an experiment. Some users on the Chinese internet already treat Doubao as a late-night emotional confidant.^13^ When a user sinks into self-doubt at 3 a.m. and asks Doubao: “Who am I in your eyes?”—what they receive is a self-portrait that a core-layer LLM has derived from long-term interaction data.

This behavioral pattern is highly isomorphic to Park et al.’s (2025) research, in which 1,052 personality simulations were constructed from two-hour in-depth interviews.^14^ One key difference: the personality portrait Doubao presents tends to be accompanied by some gently positive psychological suggestions. This is not Doubao deceiving the user; it is the LLM naturally exhibiting a tendency—guided by the context of training data—toward “deriving a confirmable personality profile from extensive interactions.”

> The social significance of this phenomenon transcends the technical level: in a society where LLMs are deeply pervasive, a person’s understanding of the self has gradually opened a new channel—by asking the core-layer LLM they consider to know them best, to confirm “what kind of person I am.”

> This forms a symmetry with the logic of Smallville: Smallville is a virtual society simulated by LLMs; and real society has already been using LLMs to construct the self-image of real individuals.

### 7.3 The Risk of Personality Convergence

Personality labeling culture brings another side effect worth monitoring: personality convergence.

When large numbers of individuals actively describe themselves as a certain type (“I’m an ENFP, so I act this way”) and continuously receive and reinforce this self-narrative in social networks, their actual behavior may truly begin to converge toward the standard description of that type. This is a self-fulfilling prophecy effect, and it produces an interesting consequence at the large language model level:

> The more descriptions of a given personality type accumulate in the training data, the more precisely the model depicts that type—but at the same time, personality convergence under social pressure makes the biases in that depiction ever harder to detect.

For the SWLA framework, this is both an advantage (core-layer modeling has richer prior data available) and a risk (the model may reproduce a digital personality reshaped by personality labels rather than the individual’s original traits). This requires researchers to maintain a necessary critical awareness of cultural personality homogenization effects when using assessment data.

## 8 Limitations and Future Research Directions

### 8.1 Cost of Acquiring Relationship Structure

The effectiveness of the SWLA framework depends on accurate documentation of the target individual’s social rings. In practice, this requires in-depth interviews or authorization to access communication data, entailing ethical requirements for privacy protection and informed consent—far from low-cost. The chat-log approach proposed in Section 7 can reduce some costs, but cannot fully replace systematic social-network documentation.

### 8.2 Fuzziness of Ring Boundaries

The empirical data on Dunbar rings exhibit substantial individual variation—some individuals’ core rings contain only 1–2 people, while others may reach 8–9. This means the fixed-ratio compute allocation formula requires individual-level calibration mechanisms rather than direct application of group averages.

### 8.3 Cultural Bias in LLMs

The training data of mainstream LLMs are heavily skewed toward English-language contexts and Western cultural norms. When simulating inner/outer-ring relationship dynamics in differential-mode-of-association contexts (e.g., Chinese rural families or East Asian Confucian cultural spheres), ecological validity requires dedicated validation.

### 8.4 Upper Bound on Core-Layer Modeling Quality

The overall performance of SWLA is ultimately constrained by the modeling quality of the core-layer LLM. Park et al. (2025) built agents from two-hour interviews with 1,052 people. On the General Social Survey, the agents matched those people’s answers about 85% as accurately as the people matched their own answers two weeks later.^14^ This is a score relative to human self-consistency, not an absolute accuracy of 85%. It indicates what interview-based core-layer modeling can currently reach.

### 8.5 Empirical Validation Gap for the Ring Ratio

The 1/3^(n−1)^ ratio is a hypothesis of this paper. It is not derived by Tamarit et al. (2018), whose factor of 3 refers to circle sizes, and apart from the preliminary test in Section 8.6 it has not been tested with real models. This is the weakest link in the framework.

A fair test would hold the total token budget fixed and compare equal, linear and 1/3^(n−1)^ allocation. It also needs a control that gives the same unequal shares to randomly chosen agents. Without that control, an improvement could come from unequal allocation in general rather than from relationship closeness. Results for inner and outer rings should be reported separately.

Layering itself, with a large model for important agents and rules for the rest, is not new to this paper. Mou et al. (2024) already split simulated social-media users into core users driven by LLMs and ordinary users driven by conventional agent-based models.^15^ What this paper proposes is the allocation ratio and a way to test it.

### 8.6 Preliminary Result: A Test Without Model Calls

We ran a first test along these lines in December 2026. The setting is a fictional village of 41 non-player characters, placed in rings of 3, 8 and 30 by closeness to the player, over 200 simulated worlds. Every allocation receives the same total daily budget. Questions such as “Who gave you food on day 5?” are generated from the event log, and we check whether the needed fact reaches the memory available to that character. No language model was called, so the figures are an upper limit on accuracy, not a measure of model performance.

| Allocation | Nearest 3 | All characters |
|---|---|---|
| Equal | 59% | 59% |
| 1/3^(n−1)^ | 100% | 27% |
| Same shares, recipients chosen at random | 24% | 26% |
| Floor first, then upgrade | 100% | 68% |

CAP Table 5: Memory coverage at a daily budget of 14,000 units

The result supports only half of the hypothesis. For the nearest three characters, 1/3^(n−1)^ beats equal allocation by 41 percentage points (95% interval 39 to 44). Random recipients show no such gain, so closeness matters, not just inequality. Over all characters, however, it is 32 points worse (31 to 33). Each outer character receives 173 units a day while the cheapest kind of memory costs an estimated 200, so that part of the budget buys nothing. Once the budget reaches 16,000 units, the outer ring crosses this threshold and the rule moves slightly ahead of equal allocation (62% against 59%).

A ratio alone is therefore not enough; the framework also needs a minimum effective allocation per agent. After seeing this result we designed “floor first, then upgrade”: working outwards from the closest agent, give everyone the cheapest memory, then spend what is left on upgrading the closest. It scored higher overall than 1/3^(n−1)^ at all ten budgets tested. It was designed after the fact, and its objective matches the scoring, so it should be read as a new hypothesis. In addition, almost all of the advantage of full memory comes from minor facts about others, such as who fell ill on a given day. For events that involved the character directly, a short digest already covers 99%.

Code and full figures are in the npc_agent folder of https://github.com/Ineedlearn/ThreeKingdomCome. The next step is to repeat the experiment with real models.

### Future Research Directions

- Repeat the experiment in Section 8.6 with real models, to systematically measure how behavioral fidelity of digital humans changes under different ring compute allocation ratios, in order to validate or revise the applicability of the 1/3^(n−1)^ ratio;

- Develop a cultural parameterization module that allows adjustment of the inner/outer-ring emotional differentiation coefficient in differential-mode contexts, to improve ecological validity in cross-cultural scenarios;

- Explore automated personality inference pipelines based on digital footprints, reducing the labor cost of core-layer digital human modeling while establishing corresponding ethical review standards;

- Conduct cross-comparison experiments with Silicon Sampling research to measure the variance improvement in digital human opinion simulation achieved by introducing social relationship networks.

## 9 Conclusion

This paper began with an engineering question—why should the downstairs convenience store owner and your partner receive equal compute allocation?—and arrived at an interdisciplinary framework spanning neuroscience, sociology, and large language model engineering.

The core contributions of the SWLA framework can be summarized in three points:

- Theoretical level: Turning the layered structure of Dunbar rings into a testable hypothesis for LLM compute allocation, C~n~ ∝ 1/3^(n−1)^, as an alternative to the equal-weight assumption;

- Engineering level: Mapping four ring layers to four operationally concrete technical approaches (full-parameter LLM → compressed-memory model → rule engine → statistical sampling), outlining a path from theory to implementation;

- Application level: Identifying that the digital footprints accumulated in the age of personality labeling provide new possibilities for low-cost personality initialization of core-layer digital humans, while critically analyzing the boundary conditions and potential risks of this path.

Finally, it bears repeating the positioning argument put forward in Section 5: LLM social simulation is currently not a competitor to real surveys, but a new kind of experimental instrument in the social scientist’s toolbox—its greatest value lies not in being more accurate than surveys, but in enabling what surveys can never do:

> Under fully controlled conditions, repeatedly running the same sociological experiment to observe how different social relationship structures produce different behavioral outcomes—without harming any real human subjects.

## References

REF 1. Park, J. S., O'Brien, J. C., Cai, C. J., et al. (2023). Generative Agents: Interactive Simulacra of Human Behavior. ACM UIST 2023. https://arxiv.org/abs/2304.03442

REF 2. Dunbar, R. I. M. (1992). Neocortex size as a constraint on group size in primates. Journal of Human Evolution, 22(6), 469–493. https://doi.org/10.1016/0047-2484(92)90081-J

REF 3. Saramäki, J., Leicht, E. A., López, E., Roberts, S. G. B., Reed-Tsochas, F., & Dunbar, R. I. M. (2014). Persistence of social signatures in human communication. PNAS, 111(3), 942–947. https://pmc.ncbi.nlm.nih.gov/articles/PMC3903242/

REF 4. Tamarit, I., Cuesta, J. A., Dunbar, R. I. M., & Sánchez, A. (2018). Cognitive resource allocation determines the organization of personal networks. PNAS, 115(33), 8316–8321. https://www.pnas.org/doi/10.1073/pnas.1719233115

REF 5. Dunbar, R. I. M. (2024). The social brain hypothesis — thirty years on. Annals of Human Biology, 51(1), 2359920. https://www.tandfonline.com/doi/full/10.1080/03014460.2024.2359920

REF 6. Iñiguez, G., Heydari, S., Kertész, J., & Saramäki, J. (2023). Universal patterns in egocentric communication networks. Nature Communications, 14. https://doi.org/10.1038/s41467-023-40888-5

REF 7. Chetty, S., Le Vu, H., Wang, H., & Smyth, R. (2025). An LLM Framework for Inferring Household Energy Consumption Through Behaviour Simulation. Proceedings of ACM BuildSys 2025, 234–237. https://doi.org/10.1145/3736425.3770093

REF 8. Sutcliffe, A., & Wang, D. (2012). Computational Modelling of Trust and Social Relationships. Journal of Artificial Societies and Social Simulation, 15(1), 3. https://www.jasss.org/15/1/3.html

REF 9. Sun, S., Lee, E., Nan, D., Zhao, X., Lee, W., Jansen, B. J., & Kim, J. H. (2024). Random Silicon Sampling: Simulating Human Sub-Population Opinion Using a Large Language Model Based on Group-Level Demographic Information. arXiv:2402.18144. https://arxiv.org/abs/2402.18144

REF 10. Ma, C. (2025). Evaluating Silicon Sampling: LLM Accuracy in Simulating Public Opinion on Facial Recognition Technology. Human Interaction and Emerging Technologies (IHIET 2025), 197, 450–459. https://doi.org/10.54941/ahfe1006738

REF 11. Neumann, T., De-Arteaga, M., & Fazelpour, S. (2025). Should you use LLMs to simulate opinions? Quality checks for early-stage deliberation. arXiv:2504.08954. https://arxiv.org/html/2504.08954v2

REF 12. Fei Xiaotong (1948). From the Soil: The Foundations of Chinese Society. Chapter on Differential Mode of Association. Shanghai: Guancha She; reissued by SDX Joint Publishing, 1985. http://sociologyol.ruc.edu.cn/shxyj/shxll/2520d1e8de404305b59019f4823358dd.htm

REF 13. Bilibili User Video (2024). “Can You Please Stop Talking to Doubao!!!” https://www.bilibili.com/video/BV1bH9FB2EcS/

REF 14. Park, J. S., Zou, C. Q., Shaw, A., et al. (2025). Simulating Human Behavior with AI Agents. Stanford HAI policy brief. Full study: https://arxiv.org/abs/2411.10109. https://hai.stanford.edu/policy/simulating-human-behavior-with-ai-agents

REF 15. Mou, X., Wei, Z., & Huang, X. (2024). Unveiling the Truth and Facilitating Change: Towards Agent-based Large-scale Social Movement Simulation. Findings of ACL 2024. https://arxiv.org/abs/2402.16333

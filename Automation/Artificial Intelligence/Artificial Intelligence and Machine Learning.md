---
type: concept
domain: automation
status: imported
aliases:
  - AI
  - ML
  - AI-ML
sources:
  - https://csrc.nist.gov/pubs/ai/100/2/e2025/final
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center-assurance/3-1-x/b_cisco_catalyst_assurance_3_1_x_ug/b_cisco_catalyst_assurance_3_1_x_ug_chapter_010.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/endpoint-analytics-1-0.html
  - https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/technical-reference/ai-enhanced-rrm-dg.html
---

# Artificial Intelligence and Machine Learning

## Example Applications

| Application | Examples |
|---|---|
|Virtual Assistant|Siri, Alexa|
|Automated-driving and robotics systems|Waymo, industrial robots|
|Recommendation systems|Netflix, YouTube|
|Chatbots|ChatGPT, Gemini|
 
## Predictive AI

Uses statistical or machine-learning models to estimate unknown or future outcomes from data.

- Applications: Healthcare, Network security, Traffic management, Business forecasting
- Advantages:
    - Improves decision-making providing actionable insights
    - Detects potential problems
- Limitations:
    - Requires high-quality, relevant data
    - Performance depends on how well patterns learned from past data generalize to the deployment environment
    - Distribution shift, biased data, or poorly calibrated uncertainty can make predictions misleading
 
### Network

**Traffic Forecasting**: Predict network traffic patterns to optimize bandwidth allocation  
**Security Threat Detection**: Identify anomalies or suspicious patterns for investigation
**Predictive Maintenance**: Anticipate hardware failure by analyzing historical and current performance data
 
## Generative AI

Uses machine learning to model patterns in existing data and generate new content.

- Application
    - Text: ChatGPT, Gemini, Copilot
    - Image: Midjourney, DALL-E
    - Video: Sora, Veo
- Advantages:
    - Great for creative tasks
    - Enables automation of content creation in various fields
- Disadvantages:
    - Risk of misuse
    - Output quality also depends on the model, supplied context, instructions, sampling, and evaluation
    - Generative systems can confidently produce false or unsupported content
 
### Network

**Network Documentation**: Generate documentation about network configuration, policies, etc  
**Configuration Generation**: Automatically generate configurations for network devices based on desired policies and requirements  
**Network Design**: Suggest optimized network layouts or modifications  
**Troubleshooting**: Produce solutions or diagnostics based on log files or error messages  
**Script Generation**: Automatically generate network automation scripts

Generated configurations, diagnostics, and scripts require deterministic validation and appropriate human review before production use.
 
## Machine Learning

Machine learning is a subset of AI in which models learn patterns from data to perform tasks without every decision rule being explicitly programmed.

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140653-0.png|Artificial Intelligence Machine Learning Supervise...]]
## Supervised Learning

Learns a mapping from inputs to labeled targets for tasks such as classification or regression.

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140656-1.png|Classified as cat Labeled training data cat dog ca...]]

- A model is evaluated on data not used for fitting to estimate how well it generalizes.
- Advantages
    - Can perform well when labels are representative and the task is well specified
    - Evaluation targets are usually clearer than in unsupervised learning
- Disadvantages:
    - Obtaining sufficient, representative labels can be expensive and time-consuming
    - Classification is limited to its defined target labels; regression predicts a numeric target
 
## Unsupervised Learning

Finds structure or relationships in unlabeled data, for example through clustering or dimensionality reduction.

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140657-2.png|Cluster 1 Unlabeled training data cat Cluster 2 1 ...]]

- Advantages:
    - No need for labeled data
    - Can reveal useful latent structure
- Limitations:
    - Results often require domain interpretation
    - Evaluation can be difficult when no ground truth is available
 
## Reinforcement Learning

An agent learns a policy by interacting with an environment and receiving reward signals, with the objective of maximizing expected cumulative reward.

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140659-3.png|1 RewardPenalty Action Learn]]

- Applications: Self-driving cars, game AI, robotics
- Advantages
    - Capable of learning complex behaviors
    - Adapt to dynamic environments
- Disadvantages:
    - Resource intensive
    - Risk of suboptimal learning if the reward system is not properly designed
 
## Deep Learning

Deep learning is a subset of machine learning based on neural networks with multiple processing layers.

- Data passes through multiple layers of nodes that can learn increasingly abstract representations.

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140701-4.png|cat Input layer Output layer Hidden layers]]

- Advantages:
    - Handle large, unstructured datasets like images, audio, text
    - Can achieve strong performance in tasks such as image recognition and natural-language processing
- Disadvantages:
    - Resource intensive
    - Models can be difficult to interpret
 
## Cisco Catalyst Center

Cisco Catalyst Center includes optional analytics, endpoint-classification, troubleshooting, and radio-management capabilities. Availability and licensing depend on the Catalyst Center and network-device releases in use.
 
### AI Network Analytics

Uses cloud-based machine learning and machine reasoning with network event data to build deployment-specific baselines, identify anomalies, and provide trends and troubleshooting insights.

- Insights and recommendation for optimizing network performance
 
### Machine Reasoning Engine

Runs knowledge-base workflows that support root-cause analysis and guided troubleshooting when network issues arise.

- Can recommend corrective actions or guide an operator through supported workflows
 
### AI Endpoint Analysis

Uses network telemetry and other configured data sources to profile endpoints by attributes such as endpoint type, operating system, hardware model, and manufacturer.

- Trust Analytics can identify selected anomalous behavior when the required telemetry and integrations are configured
 
### AI-Enhanced Radio Resource Management

Provides centralized radio-resource-management functions through compatible Catalyst Center and Catalyst 9800 deployments.

- Its control center exposes radio trends and actions intended to balance load, reduce interference, and improve coverage across access points.

---
type: concept
domain: automation
status: imported
aliases:
  - AI
  - ML
  - AI-ML
---

# Artificial Intelligence and Machine Learning

## Types

|   |   |
|---|---|
|Virtual Assistant|Siri, Alexa|
|Self-driving cars, robotics|Tesla, Waymo|
|Recommendation System|Netflix, youtube|
|Chatbots|Chatgpt, gemini|
 
## Predictive AI

Analyzes historical data to forecast future outcomes, trends, events

- Applications: Healthcare, Network security, Traffic management, Business forecasting
- Advantages:
    - Improves decision-making providing actionable insights
    - Detects potential problems
- Disadvantages
    - Requires high-quality, relevant data
    - Accuracy depends on how well the patterns in past generalize to new scenarios
    - Hallucinations: Making up wrong answers
 
### Network

**Traffic Forecasting**: Predict network traffic patterns to optimize bandwidth allocation  
**Security Threat Detection**: Identify anomalies or suspicious pattens in real-time to mitigate  
**Predictive Maintenance**: Anticipate hardware failure by analyzing historical and current performance data
 
## Generative AI

use ML to learn patterns existing data and create new content

- Application
    - Text: ChatGPT, Gemini, Copilot
    - Image: Midjourney, DALL-E
    - Video: Sora, Veo 2
- Advantages:
    - Great for creative tasks
    - Enables automation of content creation in various fields
- Disadvantages:
    - Risk of misuse
    - Generated content is only as good as the quality of training material
 
### Network

**Network Documentation**: Generate documentation about network configuration, policies, etc  
**Configuration Generation**: Automatically generate configurations for network devices based on desired policies and requirements  
**Network Design**: Suggest optimized network layouts or modifications  
**Troubleshooting**: Produce solutions or diagnostics based on log files or error messages  
**Script Generation**: Automatically generate network automation scripts
 
## Machine Learning

Machine Learning subset of AI that focuses on enabling computers to learn from data and improve without explicit programming

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140653-0.png|Artificial Intelligence Machine Learning Supervise...]]
## Supervised Learning

Trained on labeled data, correct answers provided to make predictions, classification on new data

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140656-1.png|Classified as cat Labeled training data cat dog ca...]]

- By training labeled examples, model learns to classify new, unseen data with high accuracy
- Advantages
    - Highly Accurate when labeled data is available
    - Straightforward to understand and implement
- Disadvantages:
    - Requires large, labeled datasets / can be expensive and time-consuming
    - Output is limited to the labels in the training data / Not flexible
 
## Unsupervised Learning

Given unlabled data, taksed with finding patterns, relationships within the data

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140657-2.png|Cluster 1 Unlabeled training data cat Cluster 2 1 ...]]

- Advantages:
    - No need for labeled data
    - Reveals hidden pattern
- Disadvantages:
    - Labeling of the results is required
    - Less accurate
 
## Reinforcement Learning

Model learns by interacting with the environment, receiving rewards or penalties bases on its action maximizing performance over time

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140659-3.png|1 RewardPenalty Action Learn]]

- Applications: Self-driving cars, game AI, robotics
- Advantages
    - Capable of learning complex behaviors
    - Adapt to dynamic environments
- Disadvantages:
    - Resource intensive
    - Risk of suboptimal learning if the reward system is not properly designed
 
## Deep Learning

Specialized subset of ML that uses multi-layered neutral networks to handle large datasets and perform complex tasks

- Data is passed through multiple layes of node each extracting increasingly abstract features

![[Attachments/Automation/Artificial Intelligence and Machine Learning/Exported image 20260724140701-4.png|cat Input layer Output layer Hidden layers]]

- Advantages:
    - Handle large, unstructured datasets like images, audio, text
    - State-of-the-art performance in tasks like image recognition, natural language processing (NLP), and autonomous driving
- Disadvantages:
    - Resource intensive
    - Model can be blackbox
 
## Cisco Catalyst Center

Features variety of AI-enabled features to identify issues before they impact users, reduce the time required to resolve issues, increase performance and security of the network
 
### AI Network Analytics

AI to establish baseline behavior of the network

- Insights and recommendation for optimizing network performance
 
### Machine Reasoning Engine

AI to perform root-cause analysis when network issues arise

- Suggest resolution or takes automated corrective actions
 
### AI Endpoint Analysis

Identifies and classifies devices on the network, providing detailed visibility

- Detects unauthorized or unusual behavior
 
### AI-enhanced Radio Resoure Management

Optimizes wireless network performace dynamically adjusting radio settings

- balance load, reduce interference, imporve coverage across APs

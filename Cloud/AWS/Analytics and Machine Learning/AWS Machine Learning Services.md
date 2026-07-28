---
type: concept
domain: cloud
status: reviewed
aliases:
  - Machine Learning
sources:
  - https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html
  - https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html
  - https://docs.aws.amazon.com/forecast/latest/dg/what-is-forecast.html
  - https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html
---

# AWS Machine Learning Services

Bedrock: managed access to foundation models and generative-AI capabilities,
including model customization, knowledge bases, guardrails, and agents.
Rekognition: image and video analysis, including label and face-related APIs;
face comparison does not establish identity by itself and requires responsible
human review for consequential uses.
Transcribe: automatic speech recognition.
Polly: text-to-speech.
Translate: neural machine translation.
Lex: conversational voice and text interfaces.
Connect: cloud contact center; it integrates AI capabilities but is not itself
only an ML service.
Comprehend: natural-language processing.

- Comprehend Medical is HIPAA eligible when used under the applicable AWS
  Business Associate Addendum and configured appropriately; that does not make
  a workload automatically compliant.

SageMaker AI: managed tools for building, training, tuning, and deploying
machine-learning models; broader Amazon SageMaker also provides a unified data,
analytics, and AI experience.
Kendra: ML-powered search engine
Personalize: Real-time personalized recommendations
Textract: Detect text and data in documents
Forecast: time-series forecasting, but it is no longer available to new
customers; existing customers can continue using it.
Macie: discovers and reports sensitive data and security risks in S3. It helps
identify findings but does not automatically protect or remediate every object.

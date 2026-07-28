---
type: concept
domain: cloud
status: reviewed
aliases:
  - Amplify
sources:
  - https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html
  - https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html
---

# AWS Amplify

AWS Amplify is a development platform for building, deploying, and hosting
full-stack web and mobile applications.

## Amplify Hosting

Amplify Hosting provides Git-based continuous deployment to an AWS global CDN
for static sites, single-page applications, and supported server-side rendered
frameworks.

- Connect a repository and branch to build and deploy on commits.
- Features include preview branches, custom domains, redirects, access
  controls, and atomic deployments.
- Framework and feature support varies; verify the current supported-framework
  matrix before choosing it for server-side rendering.

## Amplify Backends

Amplify Gen 2 uses a TypeScript, code-first workflow to define and deploy
backend capabilities such as data, authentication, storage, and functions.

- Amplify provisions underlying AWS resources; it does not replace the need to
  understand their permissions, security, quotas, cost, and operational
  behavior.
- The exact resources created depend on the app definition. Do not assume every
  Amplify application uses S3, CloudFront, Cognito, API Gateway, or Lambda.
- Gen 1 uses a different CLI and Amplify Studio workflow and remains documented
  separately.

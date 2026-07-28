---
type: concept
domain: cloud
status: reviewed
aliases:
  - CodePipeline
sources:
  - https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html
  - https://docs.aws.amazon.com/codepipeline/latest/userguide/action-reference.html
  - https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-connections.html
  - https://docs.aws.amazon.com/codecommit/latest/userguide/history.html
  - https://docs.aws.amazon.com/codebuild/latest/userguide/welcome.html
  - https://docs.aws.amazon.com/codedeploy/latest/userguide/welcome.html
  - https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations.html
---

# AWS CodePipeline

AWS CodePipeline is a continuous-delivery orchestration service. A pipeline
models release stages and invokes source, build, test, approval, invoke, and
deployment actions supplied by AWS services or supported integrations.

CodePipeline coordinates these actions; it does not itself compile code or
deploy every target.

Developer Pushes Code
↓
Source action
↓
CodeBuild or another build/test provider
↓
Tests
↓
CodeDeploy or another deploy provider
↓
Production

## Source Providers

AWS CodeCommit is an AWS-managed Git repository service. It is available to new
customers again as of November 25, 2025, after having been closed to them from
July 25, 2024.

- GitHub, GitLab, Bitbucket Cloud, Azure DevOps, and other supported
  repositories are separate CodePipeline source providers, commonly connected
  through AWS CodeConnections. They are not features of CodeCommit.

## CodeBuild

AWS CodeBuild is a managed build service that runs commands from a build
specification in a configured build environment.

- It can compile code, run tests, and produce artifacts or container images.
- Build behavior, credentials, caching, networking, and output depend on the
  project configuration.

## CodeDeploy

AWS CodeDeploy automates deployments to:

- EC2 and on-premises instances
- Lambda function versions
- Amazon ECS services

An AppSpec file and deployment-group settings define hooks, targets, health
criteria, and traffic behavior. Automatic rollback can be configured, but a
deployment is not inherently safe merely because it is automated.

### In-Place and Blue/Green Deployment

- **In-place:** updates existing EC2 or on-premises instances according to a
  minimum-healthy-host policy.
- **Blue/green:** deploys to a replacement environment, validates it, and then
  reroutes traffic. The details differ for EC2, Lambda, and ECS.

### Traffic Shifting

For Lambda and ECS blue/green deployments, CodeDeploy supports all-at-once,
linear, and canary traffic-shifting configurations. A canary sends an initial
percentage to the new version, waits for a configured interval, then shifts the
remainder if the deployment remains healthy.

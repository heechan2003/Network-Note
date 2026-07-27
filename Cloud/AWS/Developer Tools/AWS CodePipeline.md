---
type: concept
domain: cloud
status: imported
aliases:
  - CodePipeline
---

# AWS CodePipeline

Automation of Code Workflow

- Automatically build, test, and deploy code
- Automation of entire CI/CD workflow
 
Developer Pushes Code  
↓  
CodeBuild  
↓  
Tests  
↓  
CodeDeploy  
↓  
Production
 
## CodeCommit

Git source Code

- Github, GitLab, Bitbucket
- Stores source code
 
## CodeBuild

AWS Builds The application

- Compiles, Run tests, build docker images from source code
 
## CodeDeploy

Service that automates application deployments

- Upload new version of Code and AWS deploys automatically
 
### Deployable Services

EC2  
Lambda  
ECS
 
## Blue/Green Deployment

Environment switch from old deployment to new deployment  
100% old  
↓  
Switch  
↓  
100% new
 
## Canary Deployment

Gradual rollout from old deployment to new deployment  
90% → Version 1
 
10% → Version 2

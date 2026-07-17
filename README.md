# 🚀 AWS Resource Provisioning Tool using Python (boto3)

A menu-driven Python application that automates the provisioning and management of AWS resources using the **AWS SDK for Python (boto3)**. Instead of performing tasks manually through the AWS Management Console, users can create and manage Amazon EC2 instances and Amazon S3 buckets directly from the command line.

---

# 📖 Project Overview

This project demonstrates Infrastructure Automation using Python and AWS SDK (boto3). It provides a simple command-line interface that allows users to provision and manage AWS resources without logging into the AWS Console.

The application currently supports:

- Amazon EC2 Instance Management
- Amazon S3 Bucket Management

---

# 🎯 Objectives

- Automate EC2 instance provisioning.
- Automate Amazon S3 bucket management.
- Reduce manual AWS Console operations.
- Demonstrate AWS Infrastructure Automation using Python.

---

# 🛠️ AWS Services Used

- Amazon EC2
- Amazon S3
- AWS IAM
- AWS SDK for Python (boto3)

---

# 💻 Technologies Used

- Python 3.x
- boto3
- AWS CLI
- Git
- GitHub

---

# 📂 Project Structure

```
AWSResourceProvisioning/
│
├── screenshots/
│   ├── homepage.png
│   ├── create-instance.png
│   ├── list-instance.png
│   └── list-bucket.png
│
├── main.py
├── ec2_operations.py
├── s3_operations.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Features

## Amazon EC2

- ✅ Create Ubuntu EC2 Instance
- ✅ Name the EC2 Instance
- ✅ List EC2 Instances
- ✅ Start EC2 Instance
- ✅ Stop EC2 Instance
- ✅ Terminate EC2 Instance

## Amazon S3

- ✅ Create S3 Bucket
- ✅ List S3 Buckets
- ✅ Delete S3 Bucket

---

# 🏗️ Project Workflow

```
                 Start
                   │
                   ▼
        Launch Python Application
                   │
                   ▼
      Display Resource Menu
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
   EC2 Operations         S3 Operations
        │                     │
        ▼                     ▼
 Create • List • Start   Create • List
 Stop • Terminate        Delete Bucket
        │                     │
        └──────────┬──────────┘
                   ▼
                Display Result
                   │
                   ▼
                  Exit
```

---

# 🏛️ Architecture

```
                 User
                   │
                   ▼
           Python Application
             (main.py)
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
 ec2_operations.py      s3_operations.py
        │                     │
        ▼                     ▼
    Amazon EC2           Amazon S3
                   │
                   ▼
             AWS Cloud
```

---

# 📸 Project Screenshots

## Main Menu

<img src="screenshots/homepage.png" width="900">

---

## Create Ubuntu EC2 Instance

<img src="screenshots/create-instance.png" width="900">

---

## List EC2 Instances

<img src="screenshots/list-instance.png" width="900">

---

## Create S3 Buckets

<img src="screenshots/create-bucket.png" width="900">

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/YourGitHubUsername/AWS-Resource-Provisioning-Tool.git
```

---

## Navigate to the Project

```bash
cd AWS-Resource-Provisioning-Tool
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure AWS Credentials

```bash
aws configure
```

Provide:

- AWS Access Key ID
- AWS Secret Access Key
- Region (ap-south-1)
- Output Format (json)

---

## Run the Project

```bash
python main.py
```

---

# 🖥️ Application Menu

```
==================================================
      AWS RESOURCE PROVISIONING TOOL
==================================================

EC2 OPERATIONS

1. Create Ubuntu EC2 Instance
2. List EC2 Instances
3. Start EC2 Instance
4. Stop EC2 Instance
5. Terminate EC2 Instance

S3 OPERATIONS

6. Create S3 Bucket
7. List S3 Buckets
8. Delete S3 Bucket

9. Exit
```

---

# 📚 Learning Outcomes

Through this project, I learned:

- AWS Infrastructure Automation
- Amazon EC2 Management using boto3
- Amazon S3 Management using boto3
- Python Functions and Modular Programming
- AWS IAM Authentication
- AWS SDK (boto3)
- Git and GitHub Project Management

---

# ⭐ If you found this project useful, don't forget to give it a Star!

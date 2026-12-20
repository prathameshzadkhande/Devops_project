# End-to-End CI/CD Pipeline: Flask + Docker + Jenkins on AWS EC2

An automated two-server CI/CD pipeline that builds a containerized Python Flask application using Jenkins and deploys it to a dedicated AWS EC2 application server behind an Nginx reverse proxy.

---

## Architecture Overview

```text
+-------------------+         git push          +-----------------------------------+
|  Local Workstation| ------------------------> |              GitHub               |
|  (Windows / Git)  |                           | prathameshzadkhande/Devops_project|
+-------------------+                           +-----------------------------------+
                                                                  |
                                                                  | Pipeline SCM (git pull)
                                                                  v
+-----------------------------------------------------------------------------------+
|                               AWS Cloud (ap-south-1)                              |
|                                                                                   |
|  +----------------------------------+       SSH (ED25519) / SCP over Private IP   |
|  | EC2-01: devops-jenkins-server    |       (172.31.6.178 -> 172.31.13.160)       |
|  | - t3.small (Amazon Linux 2023)   | ------------------------------------------+ |
|  | - Java 21 + Jenkins (:8080)      |                                           | |
|  | - Docker (Image Build & Save)    |                                           | |
|  +----------------------------------+                                           v |
|                                                +--------------------------------+ |
|                                                | EC2-02: devops-app-server      | |
|                                                | - t3.micro (Amazon Linux 2023) | |
|                                                | - Docker (`flask-app` :5000)   | |
|                                                | - Nginx Reverse Proxy (:80)    | |
|                                                +--------------------------------+ |
+-----------------------------------------------------------------------------------+
                                                                  ^
                                                                  | HTTP (:80)
                                                                  |
                                                            [ End User ]
Project Structure 
                                                        
flask-cicd-app/
├── app.py              # Flask web application (port 5000)
├── requirements.txt    # Python dependencies (flask==3.1.0)
├── Dockerfile          # Container image definition (python:3.12-slim)
├── Jenkinsfile         # Declarative CI/CD pipeline
└── README.md           # Project documentation
\# Docker Lab 1 – FastAPI Containerization



\## Overview

This lab demonstrates how to containerize a FastAPI application using Docker.



The application runs inside a container built using a lightweight Python image.



---



\## Docker Configuration



\- Base Image: python:3.11-slim

\- Port Exposed: 8000

\- Server: Uvicorn



---



\## Endpoints



\- `/` → Root message

\- `/health` → Health check

\- `/info` → Custom endpoint (added modification)



---



\## Modification Added



To ensure the lab is not identical to the original repository, I added:



\- A new `/info` endpoint

\- Author metadata

\- Updated documentation



---



\## How to Run



Build:



docker build -t docker-lab1 .

Run:

docker run -p 8000:8000 docker-lab1



Access:



http://localhost:8000



http://localhost:8000/health



http://localhost:8000/info



---



\## Author

Kapish Gupta  

MLOps – Lab Assignment 2




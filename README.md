# AI Chatbot Containerization with Docker


This project demonstrates how to containerize an AI-powered chatbot backend using Docker and Docker Compose.
The application uses FastAPI as the backend API and Ollama as the local LLM serving platform. TinyLlama is used as the language model.
The project was built to learn practical Docker concepts through a real-world AI application.

---

## Architecture

User Request

↓

FastAPI Container

↓

Docker Network

↓

Ollama Container

↓

TinyLlama Model

↓

Response

---

## Technologies Used

* Python
* FastAPI
* Docker
* Docker Compose
* Ollama
* TinyLlama

---

## Volume Persistence

The Ollama model data is stored in a Docker named volume (ollama-data) so that downloaded models survive container recreation.

---

## Commands

docker build -t ai-chatbot .
docker images
docker rmi <image_id>
docker run -p 8000:8000 ai-chatbot
docker ps
docker ps -a
docker stop <container_id>
docker start <container_id>
docker rm <container_id>
docker compose up
docker compose up --build
docker compose up -d
docker compose down
docker compose ps
docker compose logs
docker compose logs -f
docker logs
docker exec -it bash
docker inspect
docker stats
docker network inspect
docker network ls
docker volume ls
docker volume inspect
docker volume rm

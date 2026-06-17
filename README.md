# Plateforme RAG IA sécurisée avec DevSecOps

## Projet

Ce projet est une plateforme intelligente basée sur la technologie **RAG (Retrieval Augmented Generation)**, intégrant une architecture sécurisée de niveau entreprise avec une approche **DevSecOps**.

L’objectif est de fournir un chatbot IA capable d’assister les employés sur des sujets liés à l’IT, la cybersécurité et les politiques internes, tout en garantissant :
- Sécurité des données
- Traçabilité des réponses
- Architecture scalable
- Pipeline DevSecOps complet

---

## Équipe du projet

- Dev Frontend : Interface utilisateur (Next.js)
- Dev Backend / RAG : API + moteur IA + retrieval system
- Dev Security / DevOps : sécurité, infrastructure, CI/CD, monitoring

---

## Stack technologique

### Frontend
- Next.js
- React

### Backend
- FastAPI (Python)
- REST API / WebSockets

### Base de données
- PostgreSQL (users, chats, logs, permissions)

### IA / RAG
- FAISS / ChromaDB (Vector Database)
- BM25 (recherche hybride)
- LLM (GPT / LLaMA 3)

### Infrastructure
- Docker
- Docker Compose
- (optionnel) Kubernetes


---

## Sécurité

- Authentification JWT
- Contrôle d’accès RBAC
- Validation des entrées
- Protection contre prompt injection
- Logs et audit system

---

## Architecture globale

User → Frontend → API → Auth → RAG Engine → Vector DB → LLM → Response + Citations

---

## Installation

Instructions à ajouter lors du setup Docker.
---

## Objectif du projet

Créer une plateforme IA sécurisée de niveau entreprise avec :

- Chatbot intelligent basé sur RAG
- Gestion des documents internes
- Système d’authentification sécurisé (RBAC)
- Audit et logging complet
- Pipeline DevSecOps automatisé

---

## Structure du projet

frontend/   → Interface utilisateur (Next.js)  
backend/    → API FastAPI  
rag/        → Moteur RAG (ingestion + retrieval)  
infra/      → Docker, CI/CD, configuration DevOps  
docs/       → Documentation technique  


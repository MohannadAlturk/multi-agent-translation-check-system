#!/bin/bash

# Multi-LLM Translation QA System - Startup Script

set -e

echo "================================"
echo "Multi-LLM Translation QA System"
echo "================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Check if Ollama is running
echo "🔍 Checking Ollama status..."
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "⚠️  Warning: Ollama is not running or not accessible at http://localhost:11434"
    echo "   Please start Ollama with: ollama serve"
    echo ""
    read -p "Do you want to continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✅ Ollama is running"
fi

# Check for required models
echo ""
echo "🔍 Checking available LLM models..."
MODELS=$(curl -s http://localhost:11434/api/tags | grep -o '"name":"[^"]*"' | cut -d'"' -f4 || echo "")

if [ -z "$MODELS" ]; then
    echo "⚠️  No models found in Ollama"
    echo "   Please install models with:"
    echo "   ollama pull qwen2.5:14b-instruct"
    echo "   ollama pull llama3.1:8b-instruct"
    echo ""
    read -p "Do you want to continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✅ Available models:"
    echo "$MODELS" | sed 's/^/   - /'
fi

# Create .env files if they don't exist
echo ""
echo "📝 Setting up environment files..."

if [ ! -f backend/.env ]; then
    echo "   Creating backend/.env from .env.example"
    cp backend/.env.example backend/.env
fi

if [ ! -f frontend/.env ]; then
    echo "   Creating frontend/.env from .env.example"
    cp frontend/.env.example frontend/.env
fi

echo "✅ Environment files ready"

# Start Docker Compose
echo ""
echo "🚀 Starting services with Docker Compose..."
docker-compose up -d

# Wait for services to be ready
echo ""
echo "⏳ Waiting for services to start..."
sleep 5

# Check if services are running
echo ""
echo "🔍 Checking service status..."

if curl -s http://localhost:8000/api/v1/health > /dev/null 2>&1; then
    echo "✅ Backend is running"
else
    echo "⚠️  Backend might not be ready yet"
fi

if curl -s http://localhost > /dev/null 2>&1; then
    echo "✅ Frontend is running"
else
    echo "⚠️  Frontend might not be ready yet"
fi

# Display access information
echo ""
echo "================================"
echo "✅ System started successfully!"
echo "================================"
echo ""
echo "Access the application:"
echo "  Frontend:  http://localhost"
echo "  Backend:   http://localhost:8000"
echo "  API Docs:  http://localhost:8000/docs"
echo ""
echo "To view logs:"
echo "  docker-compose logs -f"
echo ""
echo "To stop the system:"
echo "  docker-compose down"
echo ""

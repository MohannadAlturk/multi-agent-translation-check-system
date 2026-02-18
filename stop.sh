#!/bin/bash

# Multi-LLM Translation QA System - Stop Script

set -e

echo "================================"
echo "Stopping Multi-LLM Translation QA System"
echo "================================"
echo ""

# Stop Docker Compose services
echo "🛑 Stopping services..."
docker-compose down

echo ""
echo "✅ All services stopped successfully!"
echo ""

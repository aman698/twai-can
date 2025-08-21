#!/bin/bash
# Setup script for TWAI-CAN project

echo "Setting up TWAI-CAN project..."

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
fi

# Add all files
echo "Adding files to git..."
git add .

# Create initial commit
echo "Creating initial commit..."
git commit -m "Initial commit: TWAI-CAN project with ESP32-S3 and ZLG USB-to-CAN support"

# Add remote origin (replace with your actual URL)
echo "Adding remote origin..."
git remote add origin https://github.com/aman698/twai-can.git

# Push to main branch
echo "Pushing to main branch..."
git branch -M main
git push -u origin main

echo "Setup complete! Project is now on GitHub."
echo "Repository: https://github.com/aman698/twai-can.git"

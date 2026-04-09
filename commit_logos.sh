#!/bin/bash

# Simple script to commit current logos and manifest
# Usage: ./commit_logos.sh "Commit message"

if [ -z "$1" ]; then
  MSG="chore: update school logos and manifest"
else
  MSG="$1"
fi

echo "Staging manifest.json and logos/ directory..."
git add manifest.json logos/

# Optional: Add script and aliases for future use
git add sync_logos.py aliases.json view_logos.sh commit_logos.sh .github/workflows/release.yml

echo "Current status:"
git status --short

echo "Committing..."
git commit -m "$MSG"

echo "Done!"

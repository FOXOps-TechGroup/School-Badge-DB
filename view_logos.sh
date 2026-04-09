#!/bin/bash

# A simple script to list school-to-filename mappings from the manifest
# Usage: ./view_logos.sh [optional search pattern]

if [ ! -f manifest.json ]; then
    echo "manifest.json not found!"
    exit 1
fi

if [ -z "$1" ]; then
    echo "Listing first 20 schools in manifest.json:"
    jq -r '.schools | to_entries | .[:20] | .[] | "\(.key) -> \(.value)"' manifest.json
    echo "..."
    echo "Total schools: $(jq '.schools | length' manifest.json)"
else
    echo "Searching for '$1' in manifest.json:"
    jq -r --arg pattern "$1" '.schools | to_entries[] | select(.key | contains($pattern)) | "\(.key) -> \(.value)"' manifest.json
fi

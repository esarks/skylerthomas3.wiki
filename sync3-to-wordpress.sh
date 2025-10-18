#!/bin/bash

# SYNC3 - Push all REVISED-*.md files to WordPress
# Updates WordPress with latest local markdown content

echo "========================================="
echo "SYNC3: Pushing REVISED files to WordPress"
echo "========================================="
echo ""

# Change to skylerthomas3.wiki directory
cd /Users/paulmarshall/Documents/GitHub/skylerthomas3.wiki

# Path to sync script
SYNC_SCRIPT="/Users/paulmarshall/Documents/GitHub/SkylerThomas/wp-sync-rest.js"

# Check if sync script exists
if [ ! -f "$SYNC_SCRIPT" ]; then
    echo "ERROR: Sync script not found at $SYNC_SCRIPT"
    exit 1
fi

# Count files
FILES=(REVISED-*.md)
TOTAL=${#FILES[@]}
CURRENT=0

echo "Found $TOTAL REVISED files to sync"
echo ""

# Sync each REVISED file
for file in REVISED-*.md; do
    CURRENT=$((CURRENT + 1))
    echo "[$CURRENT/$TOTAL] Syncing $file..."

    # Run the sync script
    node "$SYNC_SCRIPT" "$file"

    # Check if sync was successful
    if [ $? -eq 0 ]; then
        echo "✓ $file synced successfully"
    else
        echo "✗ ERROR syncing $file"
    fi

    echo ""
done

echo "========================================="
echo "SYNC3 Complete!"
echo "All REVISED files pushed to WordPress"
echo "========================================="
echo ""
echo "Next step: Run WORKFLOW3 to generate epub/PDF"
echo "Command: Execute workflow3"

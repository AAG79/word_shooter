#!/bin/bash
# Test runner for Word Shooter

echo "🎯 Running Word Shooter Tests..."
echo "================================"

cd "$(dirname "$0")"

# Run tests
python3 -m pytest tests/ -v --tb=short

# Check result
if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 All tests passed! Game is ready to play!"
else
    echo ""
    echo "❌ Some tests failed. Please check the output above."
    exit 1
fi

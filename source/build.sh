#!/bin/sh
# Builds both pages: ../index.html (Chicago, the default) and ../boston.html
cd "$(dirname "$0")" && python3 build_chicago.py && perl build.pl > ../boston.html && echo "built boston.html"

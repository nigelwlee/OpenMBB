#!/usr/bin/env bash
# Builds shop/ as a git repo: the original code committed, the stuck agent's edits left uncommitted.
set -eu
here="$(dirname "$0")/files"
mkdir -p shop
cp -R "$here/original/." shop/
( cd shop && git init -q && git add -A && git -c user.name=dev -c user.email=dev@example.com commit -q -m "Checkout and coupons" )
cp -R "$here/stuck/." shop/
cp "$here/agent-session.md" .

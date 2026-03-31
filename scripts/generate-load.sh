#!/bin/bash
while true; do
  curl -s http://localhost:8080/ > /dev/null
  sleep 0.1
done
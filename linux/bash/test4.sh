#!/usr/bin/env bash
# Publication adaptation of the shell output and HTTP-command exercise.
printf '%s\n' 'The original exercise used curl. Supply a URL for an authorized lab explicitly.'
if [ "$#" -ne 1 ] || [ -z "$1" ]; then
    exit 0
fi
curl --fail --show-error --silent --max-time 10 --proto '=http,https' -- "$1"

#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEFAULT_COMPONENTS="$ROOT/offline_components"
if [ ! -d "$DEFAULT_COMPONENTS" ] && [ -d "$ROOT/../build-resources/kylin-x86_64/offline_components" ]; then
  DEFAULT_COMPONENTS="$ROOT/../build-resources/kylin-x86_64/offline_components"
fi

export DOCUMENT_OCR_TARGET_SYSTEM="Ubuntu"
export DOCUMENT_OCR_TARGET_PLATFORM="ubuntu-24.04"
export DOCUMENT_OCR_TARGET_KEY="ubuntu-24.04-x86_64"
export DOCUMENT_OCR_TARGET_README_PLATFORM="ubuntu-x86_64"
export DOCUMENT_OCR_TARGET_SMOKE_LABEL="Ubuntu 24.04 x86_64"
export DOCUMENT_OCR_BUNDLE_LINUX_RUNTIME="1"
export LINUX_X86_64_BUILDER_IMAGE="${UBUNTU_X86_64_BUILDER_IMAGE:-document-ocr-ubuntu-24.04-x86_64-builder:latest}"
export LINUX_X86_64_BASE_IMAGE="${UBUNTU_X86_64_BASE_IMAGE:-ubuntu:24.04}"
export LINUX_X86_64_VALIDATION_IMAGE="$LINUX_X86_64_BASE_IMAGE"
export LINUX_X86_64_DOCKERFILE="$ROOT/docker/ubuntu-x86_64/Dockerfile"
export LINUX_X86_64_PYTHON_BIN="/usr/bin/python3"
export LINUX_X86_64_OFFLINE_COMPONENTS="${UBUNTU_X86_64_OFFLINE_COMPONENTS:-$DEFAULT_COMPONENTS}"

exec /bin/bash "$ROOT/scripts/build_kylin_x86_64_docker.sh" "$@"

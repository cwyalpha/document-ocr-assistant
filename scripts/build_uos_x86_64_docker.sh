#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

export DOCUMENT_OCR_TARGET_SYSTEM="UOS"
export DOCUMENT_OCR_TARGET_PLATFORM="uos-v20"
export DOCUMENT_OCR_TARGET_KEY="uos-v20-x86_64"
export DOCUMENT_OCR_TARGET_README_PLATFORM="uos-x86_64"
export DOCUMENT_OCR_TARGET_SMOKE_LABEL="UOS x86_64"
export LINUX_X86_64_BUILDER_IMAGE="${UOS_X86_64_BUILDER_IMAGE:-document-ocr-uos-x86_64-builder:latest}"
export LINUX_X86_64_BASE_IMAGE="${UOS_X86_64_BASE_IMAGE:-macrosan/uos:v20-1060}"
export LINUX_X86_64_VALIDATION_IMAGE="$LINUX_X86_64_BASE_IMAGE"
export LINUX_X86_64_EXTRA_PACKAGES="${UOS_X86_64_EXTRA_PACKAGES:-google-noto-sans-cjk-sc-fonts libICE libSM xcb-util-cursor}"
export LINUX_X86_64_OFFLINE_COMPONENTS="${UOS_X86_64_OFFLINE_COMPONENTS:-$ROOT/offline_components}"

exec /bin/bash "$ROOT/scripts/build_kylin_x86_64_docker.sh" "$@"

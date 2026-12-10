#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Builds what the site takes from the askiso library, at the commit
# pinned in the Makefile (ASKISO_SHA):
#
#   .engine/askiso.wasm    pkg/iso20022 compiled to WebAssembly, the engine
#                          the workspace and the playground run in the tab
#   .engine/wasm_exec.js   the Go runtime shim for that toolchain
#   content/messages/      one page per ISO 20022 message definition,
#                          generated from the registry embedded in askiso
#
# The library's app code is used as it is: nothing here changes it.
#
# Usage: scripts/engine.sh <askiso checkout> <expected sha> <version>
set -euo pipefail

usage() {
  echo "usage: scripts/engine.sh <askiso checkout> <expected sha> <version>" >&2
  exit 2
}

[ "$#" -eq 3 ] || usage
lib=$(cd "$1" && pwd)
want=$2
version=$3
site=$(pwd)

have=$(git -C "${lib}" rev-parse HEAD)
if [ "${have}" != "${want}" ]; then
  echo "engine: ${lib} is at ${have}, expected ${want} (ASKISO_SHA)" >&2
  exit 1
fi

mkdir -p "${site}/.engine"
rm -f "${site}/.engine/askiso.wasm" "${site}/.engine/wasm_exec.js"
rm -rf "${site}/content/messages"

# `go -C` rather than `cd`, so the Go toolchain is the one this site
# pins (mise.toml, the version askiso's go.mod names), whatever the
# askiso checkout's own directory would select.
GOOS=js GOARCH=wasm go -C "${lib}" build -trimpath \
  -ldflags "-s -w -X main.buildVersion=${version}" \
  -o "${site}/.engine/askiso.wasm" ./web/wasm
root=$(go env GOROOT)
for shim in "${root}/lib/wasm/wasm_exec.js" "${root}/misc/wasm/wasm_exec.js"; do
  if [ -f "${shim}" ]; then
    cp -f "${shim}" "${site}/.engine/wasm_exec.js"
    break
  fi
done
go -C "${lib}" run ./scripts/gen-message-pages -out "${site}/content/messages"

[ -f "${site}/.engine/wasm_exec.js" ] || { echo "engine: no wasm_exec.js in GOROOT" >&2; exit 1; }
chmod u+w "${site}/.engine/wasm_exec.js"
pages=$(find "${site}/content/messages" -name '*.md' | wc -l | tr -d ' ')
size=$(du -h "${site}/.engine/askiso.wasm" | cut -f1)
echo "engine: askiso.wasm ${size}, ${pages} message pages, askiso ${want} (v${version})"

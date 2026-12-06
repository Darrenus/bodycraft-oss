#!/usr/bin/env bash
# Fetch the sample corpus: the Chinese Kubernetes documentation.
#
#   Source:  https://github.com/kubernetes/website, folder content/zh-cn/docs
#   License: CC BY 4.0, (c) The Kubernetes Authors
#   Pinned:  one commit, so that indexes, labels and results can be reproduced
#
# Only that folder is downloaded (about 1,700 Markdown files, ~19 MB of text).
# The corpus is not committed to this repository; run this script to get it.
#
#   scripts/fetch_k8s_zh.sh            # into data/k8s-zh
#   bodycraft index data/k8s-zh/content/zh-cn/docs --db data/k8s-zh.db
set -euo pipefail

COMMIT=1ca71da6203269e1e553a1c80e9e879a4bc31d29
DEST="${1:-data/k8s-zh}"

if [ -e "$DEST" ]; then
  echo "$DEST already exists; remove it first to fetch again" >&2
  exit 1
fi

git init --quiet "$DEST"
cd "$DEST"
git remote add origin https://github.com/kubernetes/website.git
git sparse-checkout set --cone content/zh-cn/docs
git fetch --quiet --depth 1 --filter=blob:none origin "$COMMIT"
git checkout --quiet FETCH_HEAD
echo "fetched $(find content/zh-cn/docs -name '*.md' | wc -l | tr -d ' ') Markdown files at ${COMMIT:0:12} into $DEST"

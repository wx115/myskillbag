#!/bin/bash
# llm-wiki 知识库初始化脚本
# 用法：bash init-wiki.sh "<wiki根路径>" "<主题>" ["<语言>"]
# 语言默认值：中文

set -e

WIKI_ROOT="${1:-$HOME/Documents/我的知识库}"
TOPIC="${2:-我的知识库}"
LANGUAGE="${3:-中文}"
DATE=$(date +%Y-%m-%d)

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TEMPLATE_DIR="${SCRIPT_DIR}/../templates"

# 安全替换函数（用 Perl 处理中文和特殊字符）
replace_vars() {
  local file="$1"
  perl -i \
    -e "s|\{\{TOPIC\}\}|${TOPIC}|g;" \
    -e "s|\{\{DATE\}\}|${DATE}|g;" \
    -e "s|\{\{WIKI_ROOT\}\}|${WIKI_ROOT}|g;" \
    -e "s|\{\{LANGUAGE\}\}|${LANGUAGE}|g;" \
    "$file"
}

echo "正在创建知识库：${WIKI_ROOT}"
echo "主题：${TOPIC}"
echo "语言：${LANGUAGE}"
echo ""

# 创建目录结构
mkdir -p "${WIKI_ROOT}/raw/articles"
mkdir -p "${WIKI_ROOT}/raw/tweets"
mkdir -p "${WIKI_ROOT}/raw/wechat"
mkdir -p "${WIKI_ROOT}/raw/xiaohongshu"
mkdir -p "${WIKI_ROOT}/raw/zhihu"
mkdir -p "${WIKI_ROOT}/raw/pdfs"
mkdir -p "${WIKI_ROOT}/raw/notes"
mkdir -p "${WIKI_ROOT}/raw/assets"
mkdir -p "${WIKI_ROOT}/wiki/entities"
mkdir -p "${WIKI_ROOT}/wiki/topics"
mkdir -p "${WIKI_ROOT}/wiki/sources"
mkdir -p "${WIKI_ROOT}/wiki/comparisons"
mkdir -p "${WIKI_ROOT}/wiki/synthesis"

echo "✓ 目录结构已创建"

# 生成 .wiki-schema.md
cp "${TEMPLATE_DIR}/schema-template.md" "${WIKI_ROOT}/.wiki-schema.md"
replace_vars "${WIKI_ROOT}/.wiki-schema.md"
echo "✓ .wiki-schema.md 已生成"

# 生成 index.md
cp "${TEMPLATE_DIR}/index-template.md" "${WIKI_ROOT}/index.md"
replace_vars "${WIKI_ROOT}/index.md"
echo "✓ index.md 已生成"

# 生成 log.md
cp "${TEMPLATE_DIR}/log-template.md" "${WIKI_ROOT}/log.md"
replace_vars "${WIKI_ROOT}/log.md"
echo "✓ log.md 已生成"

# 生成 wiki/overview.md
cp "${TEMPLATE_DIR}/overview-template.md" "${WIKI_ROOT}/wiki/overview.md"
replace_vars "${WIKI_ROOT}/wiki/overview.md"
echo "✓ wiki/overview.md 已生成"

echo ""
echo "知识库目录结构："
find "${WIKI_ROOT}" -not -path '*/\.*' | head -30 | sed 's|'"${WIKI_ROOT}"'||' | sed 's|^/||'

echo ""
echo "✓ 知识库初始化完成！"
echo ""
echo "给 agent 一个链接或文件，开始构建知识库。"

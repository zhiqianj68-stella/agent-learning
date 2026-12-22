---
name: markdown-table-formatter
description: Converts Markdown tables into compact, consistently formatted Markdown by removing unnecessary spaces around cell contents and pipe separators. Use when the user asks to compress, compact, clean up, or normalize a Markdown table.
---

# Markdown Table Formatter

## Purpose

Convert Markdown tables into a compact Markdown representation while preserving their meaning and structure.

## When to use

Activate this skill when the user asks to:
- Compress or compact a Markdown table.
- Remove unnecessary spaces from a Markdown table.
- Normalize Markdown table formatting.
- Apply the same compact table style to one or more Markdown tables.

## Formatting rules

1. Preserve all table content exactly. Do not rewrite, summarize, translate, correct, or omit cell values.
2. Preserve the number and order of columns and rows.
3. Remove whitespace immediately inside each cell:
   - Convert `| 符号  | 作用      |` to `|符号|作用|`.
   - Do not remove meaningful spaces inside the cell's actual text.
4. Remove spaces around pipe separators.
5. Normalize the separator row to match the number of columns:
   - Two columns: `|----|----|`
   - Three columns: `|----|----|----|`
   - In general, use `----` for each column.
6. Preserve inline Markdown syntax such as backticks, bold, italics, and links.
7. Preserve alignment markers (`:---`, `---:`, `:---:`) when the source explicitly uses them. Do not replace intentional alignment with plain separators.
8. Do not convert the table to HTML, CSV, or another format.
9. If the input contains multiple Markdown tables, format each table independently and preserve their order.
10. If a line is not part of the table, leave it outside the transformed table unchanged when the user asks to process a larger text block.

## Output rules

- If the user provides only a table and asks for formatting, output only the converted table.
- Do not add explanations, introductions, conclusions, or code fences unless the user explicitly requests them.
- If the input is malformed or the table structure is ambiguous, ask one concise clarification rather than guessing.

## Example

### Input

| 符号  | 作用      |
| --- | ------- |
| `-` | 左对齐     |
| `+` | 强制显示正负号 |
| `0` | 使用零填充   |

### Output

|符号|作用|
|----|----|
|`-`|左对齐|
|`+`|强制显示正负号|
|`0`|使用零填充|

## Final check

Before returning the result, verify that:
- Every original row and column is present.
- Cell contents are unchanged.
- Pipes are correctly placed.
- The separator row has the correct number of columns.
- No explanatory text was added unless requested.

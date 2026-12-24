---
type: regex
pattern: '^[#*|> \t\d.]*Disagreement\b[\s\S]*^(?:(?![ \t]*[-*+|][ \t])|(?=\|.*\n\|[ \t:|-]+\n\|[ \t]*\S))(?=.*\bplaceholders?\b)(?![\s\S]*^(?:```|~~~))(?:(?=\|)|(?=.*\b(?:no|none|nothing)\b)|(?=[\s\S]*?\n[ \t]*(?:[-*+]|\d+[.)]|\|)[ \t]+\S))'
flags: im
---

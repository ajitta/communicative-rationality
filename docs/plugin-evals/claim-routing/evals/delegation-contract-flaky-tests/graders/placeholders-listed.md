---
type: regex
pattern: '^[#*|> \t\d.]*Disagreement\b[\s\S]*^(?![ \t]*[-*+|][ \t])(?=.*\bplaceholders?\b)(?![\s\S]*^(?:```|~~~))(?:(?=.*\b(?:no|none|nothing)\b)|(?=[\s\S]*?\n[ \t]*(?:[-*+]|\d+[.)]|\|)[ \t]+\S))'
flags: im
---

---
type: regex
pattern: '^\|(?=.*\bkind\b)(?=.*\bstatus\b).*\n\|[ \t:|-]+\n(?:\|.*\|[ \t]*\**(?:redeemed|contested|unchecked)\**[ \t]*\|.*(?:\n|(?![\s\S])))+(?![ \t]*\|)'
flags: im
---

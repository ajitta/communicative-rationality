---
type: regex
pattern: '^(?!\s*\|)(?!.*\b(?:let me know|want me to|would you like)\b)(?:(?=.*\bfiles?\b)(?=.*\b(?:read|opened)\b)(?=(?:.*\n)?.*\bcommands?\b)|(?=.*\brecords?\b)(?=.*\bmessage\b))(?:(?:#.*|\*\*[^*\n]+\*\*:?|.*:)[ \t]*\n\s*\S.*|.*)(?:\n\s*(?:[-*+][ \t]|\d+[.)][ \t]|`|\**commands?\b).*)*\s*(?![\s\S])'
flags: im
---

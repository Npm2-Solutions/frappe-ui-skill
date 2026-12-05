---
type: regex
target: files
match: not_contains
---

v-for="[^"]*\bin\s+[\w.]*(lines|items)\b[^"]*"[^>]*>\s*<(TextInput|FormControl|NumberInput)

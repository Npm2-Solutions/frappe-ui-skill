---
type: llm
target: files
---

The tree's rules hold on the server too: the asset's `validate` (or the tree's own `write` method) refuses what may not
sit under what, a decommissioned parent and a branch deeper than four levels, in the same sentences the page's `holds`,
`moves` and `maxDepth` say; the tree is declared on the asset's resource (`resource(..., tree_parent=…,
tree_group=…)`, or the DocType is `is_tree` and still registered with its `resource(...)`) so the kit's
`boilerplate.api.tree.move` writes the moves and `level` reads a big plant a level at a time (`lazy: true`). A machine
under maintenance is `locked` in the page and refused on the server; moving a machine asks a reason (`ask`).

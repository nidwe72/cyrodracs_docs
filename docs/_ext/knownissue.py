"""Sphinx extension: ``{known-issue}`` — a box for a bug that affects the reader now.

The page text describes the intended behaviour ("check, don't sync"); the box
says what currently deviates and links to the bug list in the roadmap
(specs/specifications.md, "Bug list and where each bug goes"). When the
bug is fixed, delete the box; the text around it stays.

    ```{known-issue}
    Grid columns added in the config editor are saved but not used yet.
    ```

`./build.sh check` lists every box (KNOWN-ISSUE), so fixed bugs are not forgotten.
"""
from __future__ import annotations

from docutils import nodes
from sphinx.util.docutils import SphinxDirective

BUG_LIST = "specs/specifications"
# The table "Bug list and where each bug goes" (the heading this link used
# before, "Bugs found while writing the guides", no longer exists).
BUG_ANCHOR = "bug-list-and-where-each-bug-goes"


class KnownIssue(SphinxDirective):
    has_content = True

    def run(self):
        box = nodes.admonition(classes=["known-issue"])
        box += nodes.title(text="Known issue")
        self.state.nested_parse(self.content, self.content_offset, box)
        para = nodes.paragraph()
        para += nodes.Text("Listed in the roadmap: ")
        target = self.env.app.builder.get_relative_uri(self.env.docname, BUG_LIST) if hasattr(self.env.app.builder, "get_relative_uri") else ""
        para += nodes.reference("", "bug list",
                                refuri=f"{target}#{BUG_ANCHOR}", internal=True)
        para += nodes.Text(".")
        box += para
        return [box]


def setup(app):
    app.add_directive("known-issue", KnownIssue)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}

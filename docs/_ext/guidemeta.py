"""Sphinx extension: front matter of guide pages (everything outside specs/).

Every guide page starts with::

    ---
    covers:                      # code this page describes, per repo
      cyrodracs: [src/main/java/.../ViewDataService.java]
      cyrodracs_frontend: [lib/app/app_view.dart]
    verified:                    # commit per repo the page was last checked against
      cyrodracs: fe6f63b
      cyrodracs_frontend: 47b1f96
    ---

Stub pages use ``covers: {}`` and ``verified: {}``. Every repo in ``covers``
needs a ``verified`` commit. The drift check (``build.sh check``) uses both to
report pages whose code changed since they were last verified.
"""
from __future__ import annotations

import re

from docutils import nodes
from sphinx.util import logging

import frontmatter

logger = logging.getLogger(__name__)

REPOS = ("cyrodracs", "cyrodracs_frontend", "cyrodracs_db", "photracs_tests_ui", "photracs",
         "photracs_frontend", "cyrodracs_demo", "cyrodracs_demo_frontend")
SKIP = ("specs/",)
_SHA = re.compile(r"^[0-9a-f]{7,40}$")


def on_doctree_read(app, doctree):
    docname = app.env.docname
    if docname.startswith(SKIP) or docname == app.config.root_doc:
        return
    meta = frontmatter.read(app.env.doc2path(docname))

    def warn(msg):
        logger.warning(f"guide front matter: {msg}", location=(docname, 1), type="guidemeta")

    covers, verified = meta.get("covers"), meta.get("verified")
    if not isinstance(covers, dict) or not isinstance(verified, dict):
        warn("needs 'covers' and 'verified' mappings (use {} for stubs)")
        return
    for repo, files in covers.items():
        if repo not in REPOS:
            warn(f"unknown repo {repo!r} in covers (allowed: {', '.join(REPOS)})")
        if not isinstance(files, list) or not all(isinstance(f, str) for f in files):
            warn(f"covers.{repo} must be a list of paths")
        if repo not in verified:
            warn(f"covers {repo!r} but has no verified commit for it")
    for repo, sha in verified.items():
        if not _SHA.match(str(sha)):
            warn(f"verified.{repo} {sha!r} is not a commit hash")
    if covers and verified:
        # Footer generated from the front matter, so it can never disagree with it.
        para = nodes.paragraph(classes=["guide-verified"])
        para += nodes.emphasis(text="Checked against the code at: ")
        for i, (repo, sha) in enumerate(sorted(verified.items())):
            para += nodes.Text((", " if i else "") + f"{repo} ")
            para += nodes.literal(text=str(sha))
        section = next(iter(doctree.findall(nodes.section)), None)
        (section if section is not None else doctree).append(para)


def setup(app):
    app.connect("doctree-read", on_doctree_read)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}

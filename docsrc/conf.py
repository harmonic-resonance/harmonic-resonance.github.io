from pathlib import Path
from photon_platform.publish.global_conf import *  # noqa: F403

version = ""

org = "harmonic-resonance"
org_name = "HARMONIC resonance"

repo = "harmonic-resonance.github.io"
repo_name = "HARMONIC resonance"

setup_globals(org, org_name, repo, repo_name)
register_sisters("orders", org="harmonic-resonance")

card_sites = {
    "orders": "https://harmonic-resonance.github.io/orders",
}

card_site_meta = {
    "orders": {
        "kinds": ["Orders", "Musicology"],
        "topics": ["Tuning", "Tonnetz", "Orders", "Groove"],
        "github_url": "https://github.com/harmonic-resonance/orders",
        "project_description": (
            "Classic musical, harmonic, and tuning canons — Euclid's Sectio Canonis, "
            "Ptolemy/Zarlino just intonation, Euler 5-limit Tonnetz & Gradus Suavitatis, "
            "Partch 43-tone, Gregorian Octoechos, Fux counterpoint, and Euclidean groove rhythms."
        ),
    },
}

if "autoapi.extension" in extensions:
    extensions.remove("autoapi.extension")

# Keep only local inventories present on disk for warning-free offline builds
for _key in list(intersphinx_mapping.keys()):
    _entry = intersphinx_mapping[_key]
    _target = _entry[1] if isinstance(_entry, tuple) and len(_entry) >= 2 else None
    _local = _target[0] if isinstance(_target, tuple) and _target else _target
    if not (isinstance(_local, str) and Path(_local).is_file()):
        intersphinx_mapping.pop(_key, None)

html_theme = "foundation"
site_title = "HARMONIC resonance"
project = site_title
html_title = site_title
blog_title = site_title
html_logo = "_static/medallion.svg"
html_favicon = "_static/logo.png"

html_baseurl = "https://harmonic-resonance.github.io/"
html_base_url = "https://harmonic-resonance.github.io/"
blog_baseurl = "https://harmonic-resonance.github.io/"

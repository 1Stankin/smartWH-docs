"""Common settings for the Russian and English editions."""

from pathlib import Path

DOCS = Path(__file__).resolve().parent

project = "Smart Warehouse"
author = "1Stankin"
copyright = "2026, 1Stankin"
locale_dirs = [str(DOCS / "locales")]
extensions = ["myst_parser"]
myst_enable_extensions = ["colon_fence"]
templates_path = [str(DOCS / "_templates")]
html_theme_path = [str(DOCS / "_themes")]
html_theme = "warehouse"
html_title = project
html_favicon = str(DOCS / "assets/branding/logo.svg")
html_static_path = [str(DOCS / "assets/video")]
html_js_files = ["warehouse.js"]
html_copy_source = False
html_show_sourcelink = False
html_use_index = False

# Short labels fit the desktop client's navigation rail. Page titles and order
# come from the current edition's toctrees.
SECTIONS = {
    "getting-started/index": ("package", "Быстрый старт", "Getting started"),
    "operator/index": ("layout-grid", "Оператору", "Operators"),
    "storekeeper/index": ("clipboard-check", "Кладовщику", "Warehouse workers"),
    "development/index": ("adjustments-horizontal", "Разработчику", "Developers"),
    "demo/index": ("list-details", "Демонстрация", "Demonstration"),
}


def add_page_navigation(app, pagename, templatename, context, doctree):
    env = app.env
    sections = []
    for doc in env.toctree_includes.get(env.config.root_doc, ()):
        title = env.titles[doc].astext()
        icon, ru, en = SECTIONS.get(doc, ("list-details", title, title))
        children = [
            (child, env.titles[child].astext())
            for child in env.toctree_includes.get(doc, ())
        ]
        sections.append({
            "doc": doc,
            "icon": icon,
            "label": ru if env.config.language == "ru" else en,
            "children": children,
            "active": pagename == doc or pagename in env.toctree_includes.get(doc, ()),
        })
    context["sections"] = sections
    context["translated_route"] = app.builder.get_target_uri(pagename)


def setup(app):
    app.connect("html-page-context", add_page_navigation)
    return {"parallel_read_safe": True, "parallel_write_safe": True}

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
html_theme = "furo"
html_title = project
html_logo = str(DOCS / "assets/branding/logo.svg")
html_favicon = html_logo
html_static_path = [str(DOCS / "assets/styles"), str(DOCS / "assets/video")]
html_css_files = ["warehouse.css"]
html_copy_source = False
html_show_sourcelink = False
html_show_sphinx = False
html_use_index = False
html_theme_options = {
    "top_of_page_buttons": [],
    "light_css_variables": {
        "color-brand-primary": "#a42c24",
        "color-brand-content": "#a42c24",
        "color-sidebar-background": "#faf9f7",
    },
    "dark_css_variables": {
        "color-brand-primary": "#ffac96",
        "color-brand-content": "#ffac96",
    },
}
html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "languages.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/scroll-end.html",
    ],
}


def add_language_links(app, pagename, templatename, context, doctree):
    # Both builds use the same document names and live at sibling URLs.
    context["translated_route"] = app.builder.get_target_uri(pagename)


def setup(app):
    app.connect("html-page-context", add_language_links)
    return {"parallel_read_safe": True, "parallel_write_safe": True}

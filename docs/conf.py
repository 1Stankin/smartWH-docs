"""Common settings for the Russian and English editions."""

from pathlib import Path, PurePosixPath

from docutils import nodes
from docutils.parsers.rst.directives.images import Figure

DOCS = Path(__file__).resolve().parent

project = "Smart Warehouse"
locale_dirs = [str(DOCS / "locales")]
extensions = ["myst_parser"]
myst_enable_extensions = ["colon_fence"]
templates_path = [str(DOCS / "_templates")]
html_theme_path = [str(DOCS / "_themes")]
html_theme = "warehouse"
html_title = project
html_favicon = str(DOCS / "_themes/warehouse/static/branding/logo-dark.svg")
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
    "administration/index": ("list-details", "Администратору", "Administrators"),
    "development/index": ("adjustments-horizontal", "Разработчику", "Developers"),
}


class ThemeScreenshot(Figure):
    """Render a screenshot and its -dark counterpart with one caption."""

    option_spec = {name: Figure.option_spec[name] for name in ("alt", "width")}

    def run(self):
        self.options.setdefault("width", "760px")
        result = super().run()
        figure = result[0]
        if not isinstance(figure, nodes.figure):
            return result

        light = figure[0]
        light["loading"] = "lazy"
        dark = light.deepcopy()
        path = PurePosixPath(light["uri"])
        dark["uri"] = str(path.with_stem(f"{path.stem}-dark"))

        figure["classes"].append("theme-screenshot")
        figure.remove(light)
        variants = nodes.container(
            "",
            nodes.container("", light, classes=["screenshot-light"]),
            nodes.container("", dark, classes=["screenshot-dark"]),
        )
        figure.insert(0, variants)
        return result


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
    app.add_directive("screenshot", ThemeScreenshot)
    app.connect("html-page-context", add_page_navigation)
    return {"parallel_read_safe": True, "parallel_write_safe": True}

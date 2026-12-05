(() => {
    const root = document.documentElement;
    const mobile = window.matchMedia("(max-width: 760px)");
    const compact = window.matchMedia("(max-width: 1120px)");

    function readPreference(key) {
        try {
            return localStorage.getItem("smartwh-docs-" + key);
        } catch {
            return null;
        }
    }

    function savePreference(key, value) {
        try {
            localStorage.setItem("smartwh-docs-" + key, value);
        } catch {
            // The chosen mode still applies to the current page with storage disabled.
        }
    }

    let sidebarPreference = readPreference("sidebar");
    function desktopSidebar() {
        return sidebarPreference || (compact.matches ? "compact" : "expanded");
    }

    root.dataset.theme = readPreference("theme") === "dark" ? "dark" : "light";
    root.dataset.sidebar = desktopSidebar();
    root.dataset.drawer = "closed";

    document.addEventListener("DOMContentLoaded", () => {
        const sidebar = document.querySelector(".app-sidebar");
        const topbar = document.querySelector(".app-topbar");
        const main = document.querySelector(".app-main");
        const toggle = document.querySelector(".sidebar-toggle");
        const close = document.querySelector(".sidebar-close");
        const backdrop = document.querySelector(".sidebar-backdrop");
        const theme = document.querySelector(".theme-toggle");

        const searchField = topbar.querySelector('input[name="q"]');
        const fullPlaceholder = searchField.placeholder;

        const sectionLinks = sidebar.querySelectorAll(".nav-group > a");

        function updateSidebar() {
            searchField.placeholder = mobile.matches ? searchField.dataset.shortPlaceholder : fullPlaceholder;
            const drawerOpen = mobile.matches && root.dataset.drawer === "open";
            const expanded = mobile.matches ? drawerOpen : root.dataset.sidebar === "expanded";
            const label = mobile.matches
                ? (expanded ? toggle.dataset.close : toggle.dataset.open)
                : (expanded ? toggle.dataset.collapse : toggle.dataset.expand);

            for (const link of sectionLinks) {
                if (!mobile.matches && !expanded) link.title = link.getAttribute("aria-label");
                else link.removeAttribute("title");
            }
            sidebar.inert = mobile.matches && !drawerOpen;
            topbar.inert = drawerOpen;
            main.inert = drawerOpen;
            toggle.setAttribute("aria-expanded", String(expanded));
            toggle.setAttribute("aria-label", label);
            toggle.title = label;
        }

        function setDrawer(open) {
            root.dataset.drawer = open ? "open" : "closed";
            updateSidebar();
            (open ? close : toggle).focus();
        }

        function toggleSidebar() {
            if (mobile.matches) {
                setDrawer(root.dataset.drawer !== "open");
            } else {
                sidebarPreference = root.dataset.sidebar === "expanded" ? "compact" : "expanded";
                root.dataset.sidebar = sidebarPreference;
                savePreference("sidebar", sidebarPreference);
                updateSidebar();
            }
        }

        function resizeSidebar() {
            const focusWasInSidebar = sidebar.contains(document.activeElement);
            root.dataset.drawer = "closed";
            root.dataset.sidebar = desktopSidebar();
            updateSidebar();
            if (mobile.matches && focusWasInSidebar) toggle.focus();
        }

        function setTheme(mode) {
            root.dataset.theme = mode;
            theme.setAttribute("aria-pressed", String(mode === "dark"));
        }

        toggle.addEventListener("click", toggleSidebar);
        close.addEventListener("click", () => setDrawer(false));
        backdrop.addEventListener("click", () => setDrawer(false));
        mobile.addEventListener("change", resizeSidebar);
        compact.addEventListener("change", resizeSidebar);
        theme.addEventListener("click", () => {
            const mode = root.dataset.theme === "light" ? "dark" : "light";
            setTheme(mode);
            savePreference("theme", mode);
        });

        sidebar.addEventListener("keydown", event => {
            if (event.key !== "Tab" || root.dataset.drawer !== "open") return;
            const links = sidebar.querySelectorAll("a[href], button");
            const boundary = event.shiftKey ? links[0] : links[links.length - 1];
            if (document.activeElement === boundary) {
                event.preventDefault();
                (event.shiftKey ? links[links.length - 1] : links[0]).focus();
            }
        });
        sidebar.addEventListener("click", event => {
            if (root.dataset.drawer === "open" && event.target.closest("a[href]")) {
                setDrawer(false);
            }
        });

        document.addEventListener("keydown", event => {
            if (event.key === "Escape" && root.dataset.drawer === "open") {
                setDrawer(false);
            } else if (event.key.toLowerCase() === "b" && (event.ctrlKey || event.metaKey)
                && !event.altKey && !event.shiftKey && !event.target.isContentEditable
                && !event.target.closest("input, textarea, select")) {
                event.preventDefault();
                toggleSidebar();
            }
        });

        // Search results share one query parameter across language editions.
        if (document.querySelector(".is-search")) {
            const query = new URLSearchParams(location.search).get("q");
            if (query) {
                const alternate = document.querySelector(".languages a");
                const target = new URL(alternate.href);
                target.searchParams.set("q", query);
                alternate.href = target.href;
            } else {
                topbar.querySelector('input[name="q"]').focus();
            }
        }

        // The contents card precedes the article on small screens.
        const contents = document.querySelector(".page-toc details");
        if (contents) {
            const inlineContents = window.matchMedia("(max-width: 960px)");
            const syncContents = () => { contents.open = !inlineContents.matches; };
            inlineContents.addEventListener("change", syncContents);
            syncContents();
        }

        setTheme(root.dataset.theme);
        updateSidebar();
    });
})();

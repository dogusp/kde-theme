"""Ion file types: source code, scripts, data and configuration, the web.

Code shares the text family's violet tile; a language is told by its glyph, a plain geometric mark
(no letters): Python's two interlocked halves, Rust's cog, C's hexagon, Go's ring in motion, Java's
cup. Scripts that run are green (the executable family); the web is blue.
"""

from items_parts import page_item

V, G, B = "violet", "green", "blue"

page_item("text-x-script", [
    "text-x-script", "text-x-source", "text-x-generic-source", "application-x-source", "text-x-haskell", "text-x-literate-haskell",
    "text-x-pascal", "text-x-fortran", "text-fortran", "text-x-adasrc", "text-x-ada", "text-x-nim", "text-x-tcl", "text-x-r",
    "text-x-matlab", "text-x-octave", "text-x-lua", "application-x-lua", "application-x-php", "text-x-php", "application-x-perl",
    "text-x-perl", "text-x-qml", "application-x-awk", "application-x-m4", "text-x-objcsrc", "text-x-objchdr", "text-x-ocaml",
    "text-x-erlang", "text-x-elixir", "text-x-clojure", "text-x-common-lisp", "text-x-emacs-lisp", "text-x-scheme",
    "text-x-dart", "text-x-swift", "text-x-zig", "text-x-vala", "text-x-d", "text-x-dsrc", "text-x-julia", "text-x-verilog",
    "text-x-vhdl", "text-x-asm", "text-x-nasm", "text-x-gdscript", "application-x-gdscript", "application-x-godot-project",
    "application-x-godot-resource", "application-x-godot-scene", "application-x-godot-shader", "text-x-glsl", "text-x-hlsl",
    "text-x-cuda", "text-x-meson", "text-x-nix", "text-x-terraform", "text-x-hcl", "text-x-protobuf", "text-x-graphql",
    "text-x-svelte", "text-x-vue", "application-x-plasma", "text-x-kaitai-struct", "text-x-groovy", "text-x-gradle"],
    "code", V)
page_item("text-x-python", ["text-x-python", "text-x-python2", "text-x-python3", "application-x-python",
                            "application-x-python-code", "application-x-python-bytecode", "application-x-ipynb+json",
                            "text-x-cython", "text-x-python-requirements"], "python", V)
page_item("text-rust", ["text-rust", "text-x-rust", "application-x-rust"], "gear", V)
page_item("text-x-csrc", ["text-x-csrc", "text-x-c", "text-x-chdr", "text-x-c-header"], "hexagon", V)
page_item("text-x-c++src", ["text-x-c++src", "text-x-c++", "text-x-cpp", "text-x-c++hdr", "text-x-hpp", "text-x-csharp",
                            "text-csharp", "text-x-objc++src"], "hexagon-plus", V)
page_item("text-x-go", ["text-x-go", "text-x-gosrc", "text-x-go-mod", "text-x-go-sum"], "go", V)
page_item("text-javascript", ["text-javascript", "text-x-javascript", "application-javascript", "application-x-javascript",
                              "application-ecmascript", "text-ecmascript", "text-jsx", "text-x-jsx",
                              "application-x-javascript-module"], "braces-dot", V)
page_item("text-x-typescript", ["text-x-typescript", "application-x-typescript", "text-typescript", "application-typescript",
                                "text-x-tsx", "text-tsx"], "braces-colon", V)
page_item("text-x-java", ["text-x-java", "text-x-java-source", "application-x-java", "application-x-java-applet",
                          "application-x-jar", "application-x-java-archive", "application-java-archive",
                          "application-x-java-jnlp-file", "text-x-kotlin", "text-x-scala", "application-x-java-keystore"],
          "cup", V)
page_item("application-x-ruby", ["application-x-ruby", "text-x-ruby", "application-x-ruby-gem", "text-x-gemfile"], "gem", V)
page_item("application-sql", ["application-sql", "text-x-sql", "application-x-sql"], "database", V)
page_item("text-x-patch", ["text-x-patch", "text-x-diff", "application-x-patch", "text-x-reject"], "diff", V)

page_item("application-json", ["application-json", "text-json", "application-x-json", "application-json-patch+json",
                               "application-geo+json", "application-ld+json", "application-schema+json", "text-x-json5",
                               "application-json5", "application-x-ndjson", "application-jsonl"], "braces", V)
page_item("application-x-yaml", ["application-x-yaml", "application-yaml", "text-x-yaml", "text-yaml", "text-x-ansible"],
          "indent", V)
page_item("application-xml", [
    "application-xml", "text-xml", "text-x-xslfo", "application-xslt+xml", "application-xsd", "text-x-dtd",
    "application-xml-dtd", "application-relaxng", "text-sgml", "application-rdf+xml", "text-rdf", "text-rdf+xml",
    "text-x-opml", "application-xml-external-parsed-entity", "application-x-xbel", "application-vnd.nokia.xml.qt.resource",
    "application-x-qrc", "application-x-kcfg", "application-x-kxmlgui", "application-vnd.google-earth.kml+xml",
    "application-x-marble", "application-gpx+xml", "application-x-gpx+xml", "application-wsdl+xml"], "chevrons", V)
page_item("text-x-config", [
    "text-x-config", "application-toml", "text-x-toml", "application-x-toml", "text-x-ini", "text-x-ini-file",
    "application-x-desktop-config", "application-x-kcsrc", "application-x-theme", "text-x-properties", "text-x-java-properties",
    "text-x-editorconfig", "text-x-cmake-cache", "application-x-openvpn-profile", "application-x-cisco-vpn-settings",
    "application-x-wireguard-profile", "application-x-netrc", "text-x-dotenv"], "sliders", V)

page_item("application-x-shellscript", [
    "application-x-shellscript", "text-x-shellscript", "application-x-executable-script", "text-x-sh", "application-x-sh",
    "application-x-csh", "text-x-csh", "application-x-zsh", "text-x-zsh", "text-x-fish", "application-x-fish",
    "text-x-powershell", "application-x-powershell", "application-x-bat", "application-x-msdos-program-script",
    "text-x-makefile", "text-x-cmake", "text-dockerfile", "text-x-dockerfile", "text-x-containerfile", "text-x-justfile",
    "text-x-rpm-spec", "text-x-systemd-unit", "application-x-ms-shortcut-script", "text-x-nushell"], "prompt", G)

page_item("text-html", ["text-html", "application-xhtml+xml", "viewhtml", "text-x-html", "application-x-mswinurl",
                        "text-x-uri", "application-x-mozilla-bookmarks", "application-x-ms-shortcut", "x-kde-nsplugin-generated",
                        "text-x-mhtml", "application-x-mimearchive-html", "multipart-related", "text-x-php-html",
                        "text-x-handlebars-template", "text-x-twig", "text-x-jinja", "text-x-django"], "globe", B)
page_item("text-css", ["text-css", "text-x-css", "text-x-sass", "text-x-scss", "text-x-less", "text-x-stylus",
                       "application-x-qt-stylesheet"], "brush", B)
page_item("application-rss+xml", ["application-rss+xml", "application-atom+xml", "text-x-opml+xml", "application-x-rss+xml",
                                  "application-x-podcast", "podcast", "x-media-podcast"], "rss", "amber")

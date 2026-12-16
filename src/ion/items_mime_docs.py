"""Ion file types: text, office documents, PDF, books, mail, calendars and contacts.

Every file is the one page (items_parts.page) with its family's tile and glyph: text in violet,
documents (and the office's own kinds: formulas, databases, calendars, contacts, mail) in blue,
spreadsheets in green, presentations in amber, PDF and print in red, books in amber.
"""

from items_parts import page_item

page_item("text-plain", ["text-plain", "text-x-generic", "text-x-plain", "text-x-readme", "text-x-authors", "text-x-copying",
                         "text-x-credits", "text-x-install", "text-x-nfo", "text-x-changelog", "text-enriched",
                         "text-x-katefilelist", "text-x-texinfo", "text-troff", "text-x-troff-man", "application-x-troff-man",
                         "text-x-generic-template", "application-x-zerosize", "text-x-ldif", "text-x-hex",
                         "text-vnd.abc", "text-x-lilypond", "text-x-xmcd", "text-xmcd", "text-vnd.wap.wml"],
          "lines", "violet")
page_item("text-x-log", ["text-x-log", "text-x-apport", "text-vnd.kde.kcrash-report", "application-x-core-dump",
                         "text-x-systemd-journal"], "list", "violet")
page_item("text-markdown", ["text-markdown", "text-x-markdown", "text-x-web-markdown", "text-wiki", "text-x-tex",
                            "text-x-bibtex", "application-x-lyx", "text-vnd.typst", "text-x-rst", "text-x-asciidoc",
                            "text-org", "text-x-org"], "hash", "violet")

page_item("x-office-document", [
    "x-office-document", "x-office-document-template", "application-vnd.oasis.opendocument.text",
    "application-vnd.oasis.opendocument.text-template", "application-vnd.oasis.opendocument.text-master",
    "application-vnd.oasis.opendocument.text-master-template", "application-vnd.oasis.opendocument.text-web",
    "application-vnd.oasis.opendocument.web-template", "application-msword", "application-msword-template",
    "application-vnd.ms-word", "application-vnd.ms-word.document.macroenabled.12", "application-vnd.ms-word.template.macroenabled.12",
    "application-vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application-vnd.openxmlformats-officedocument.wordprocessingml.template", "application-rtf", "text-rtf",
    "application-x-abiword", "application-vnd.wordperfect", "application-x-kword", "application-x-mswrite",
    "application-x-applix-word", "application-vnd.sun.xml.writer", "application-vnd.sun.xml.writer.global",
    "application-vnd.sun.xml.writer.template", "application-vnd.stardivision.writer", "application-sxw",
    "application-vnd.ms-works", "application-x-iwork-pages-sffpages", "application-vnd.apple.pages",
    "application-wps-office.doc", "application-wps-office.docx", "application-wps-office.dot", "application-wps-office.dotx",
    "libreoffice-text", "libreoffice-text-template", "libreoffice-oasis-text", "libreoffice-oasis-text-template",
    "libreoffice-master-document", "libreoffice-oasis-master-document", "libreoffice-oasis-web-template",
    "application-vnd.ms-infopath", "application-vnd.ms-publisher", "vnd.ms-publisher", "application-vnd.scribus",
    "application-x-scribus", "odf", "application-vnd.oasis.opendocument.text-flat-xml", "application-x-docbook+xml"],
    "doc", "blue")

page_item("x-office-spreadsheet", [
    "x-office-spreadsheet", "x-office-spreadsheet-template", "application-vnd.oasis.opendocument.spreadsheet",
    "application-vnd.oasis.opendocument.spreadsheet-template", "application-vnd.oasis.opendocument.spreadsheet-flat-xml",
    "application-vnd.ms-excel", "application-vnd.ms-excel.addin.macroenabled.12",
    "application-vnd.ms-excel.sheet.binary.macroenabled.12", "application-vnd.ms-excel.sheet.macroenabled.12",
    "application-vnd.ms-excel.template.macroenabled.12", "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "application-vnd.openxmlformats-officedocument.spreadsheetml.template", "text-csv", "text-x-csv",
    "text-tab-separated-values", "application-x-gnumeric", "application-x-quattropro", "application-x-applix-spreadsheet",
    "application-x-siag", "application-x-kspread", "application-vnd.sun.xml.calc", "application-vnd.sun.xml.calc.template",
    "application-vnd.stardivision.calc", "application-vnd.lotus-1-2-3", "application-x-iwork-numbers-sffnumbers",
    "application-wps-office.xls", "application-wps-office.xlsx", "application-wps-office.xlt", "application-wps-office.xltx",
    "libreoffice-spreadsheet", "libreoffice-spreadsheet-template", "libreoffice-oasis-spreadsheet",
    "libreoffice-oasis-spreadsheet-template", "application-x-kmymoney", "application-x-skg", "application-x-skgc",
    "application-x-labplot2"], "table", "green")

page_item("x-office-presentation", [
    "x-office-presentation", "x-office-presentation-template", "application-vnd.oasis.opendocument.presentation",
    "application-vnd.oasis.opendocument.presentation-template", "application-vnd.oasis.opendocument.presentation-flat-xml",
    "application-vnd.ms-powerpoint", "application-vnd.ms-powerpoint.addin.macroenabled.12",
    "application-vnd.ms-powerpoint.presentation.macroenabled.12", "application-vnd.ms-powerpoint.slide.macroenabled.12",
    "application-vnd.ms-powerpoint.slideshow.macroenabled.12", "application-vnd.ms-powerpoint.template.macroenabled.12",
    "application-vnd.openxmlformats-officedocument.presentationml.presentation",
    "application-vnd.openxmlformats-officedocument.presentationml.slideshow",
    "application-vnd.openxmlformats-officedocument.presentationml.template", "application-vnd.sun.xml.impress",
    "application-vnd.sun.xml.impress.template", "application-vnd.stardivision.impress", "application-x-kpresenter",
    "application-x-iwork-keynote-sffkey", "application-wps-office.ppt", "application-wps-office.pptx",
    "application-wps-office.pot", "application-wps-office.potx", "libreoffice-presentation",
    "libreoffice-presentation-template", "libreoffice-oasis-presentation", "libreoffice-oasis-presentation-template"],
    "slide", "amber")

page_item("x-office-drawing", [
    "x-office-drawing", "x-office-drawing-template", "application-vnd.oasis.opendocument.graphics",
    "application-vnd.oasis.opendocument.graphics-template", "application-vnd.oasis.opendocument.drawing",
    "application-vnd.oasis.opendocument.drawing.template", "application-vnd.oasis.opendocument.draw.template",
    "application-vnd.sun.xml.draw", "application-vnd.sun.xml.draw.template", "application-vnd.stardivision.draw",
    "application-vnd.visio", "application-vnd.ms-visio.drawing.main+xml", "application-illustrator", "application-x-kontour",
    "application-x-tgif", "image-x-xfig", "image-vnd.dwg", "image-vnd.dgn", "image-vnd.dxf", "image-svg+xml",
    "image-svg+xml-compressed", "image-x-svg+xml", "application-x-egon", "libreoffice-drawing", "libreoffice-drawing-template",
    "libreoffice-oasis-drawing", "libreoffice-oasis-drawing-template", "application-x-qet-element", "application-x-qet-project",
    "application-x-designer", "application-xmind"], "pen", "red")

page_item("x-office-formula", [
    "application-vnd.oasis.opendocument.formula", "application-vnd.oasis.opendocument.formula-template",
    "application-vnd.sun.xml.math", "application-vnd.stardivision.math", "application-x-kformula", "application-mathml+xml",
    "libreoffice-formula", "libreoffice-oasis-formula", "text-mathml"], "radical", "blue")

page_item("x-office-database", [
    "application-vnd.oasis.opendocument.database", "application-vnd.sun.xml.base", "application-vnd.ms-access",
    "application-x-msaccess", "application-x-sqlite2", "application-x-sqlite3", "application-vnd.sqlite3",
    "application-x-kexiproject-sqlite", "application-x-kexiproject-sqlite2", "application-x-kexiproject-sqlite3",
    "application-x-kexiproject-shortcut", "application-x-kexi-connectiondata", "libreoffice-database",
    "libreoffice-oasis-database", "application-x-rdata", "application-x-dbf", "application-vnd.oasis.opendocument.chart",
    "application-x-root"], "database", "blue")

page_item("application-pdf", [
    "application-pdf", "viewpdf", "application-x-pdf", "application-postscript", "viewps", "image-x-eps",
    "application-x-gzpostscript", "application-x-bzpostscript", "application-oxps", "application-vnd.ms-xpsdocument",
    "image-vnd.djvu", "image-vnd.djvu+multipage", "application-x-dvi", "viewdvi", "application-x-bzdvi", "application-x-gzdvi",
    "application-x-cbr", "application-x-cbz", "application-x-cb7", "application-x-cbt", "application-vnd.comicbook+zip",
    "application-vnd.comicbook-rar"], "doc", "red")

page_item("application-epub+zip", [
    "application-epub+zip", "application-x-mobipocket-ebook", "application-vnd.amazon.mobi8-ebook",
    "application-x-fictionbook+xml", "application-x-zip-compressed-fb2", "application-x-chm", "application-vnd.ms-htmlhelp",
    "application-x-kvtml", "text-x-bibtex-database", "viewbib"], "ebook", "amber")

page_item("x-office-calendar", ["x-office-calendar", "text-calendar", "text-vcalendar", "text-x-vcalendar",
                                "application-ics", "text-x-icalendar"], "calendar", "blue")
page_item("x-office-contact", ["x-office-contact", "x-office-address-book", "text-vcard", "text-x-vcard", "text-directory",
                               "x-mail-distribution-list"], "person", "blue")
page_item("message-rfc822", ["message-rfc822", "message", "message-news", "message-partial", "message-x-gnu-rmail",
                             "application-mbox", "application-msoutlook", "application-vnd.ms-outlook",
                             "application-vnd.stardivision.mail", "message-delivery-status", "message-disposition-notification"],
          "mail", "blue")
page_item("application-x-gettext-translation", [
    "application-x-gettext-translation", "text-x-gettext-translation", "text-x-gettext-translation-template", "text-x-po",
    "text-x-pot", "application-x-xliff", "application-x-xliff+xml", "text-vnd.trolltech.linguist", "application-x-linguist",
    "application-x-qt-translation"], "bubble", "violet")

.pragma library
// File name suffix -> the icon theme's MIME type icon (Breeze names them after the type, with "-"
// for "/"). QML has no MIME database; this covers what lands in Downloads, the rest is "unknown".
const BY_SUFFIX = {
    pdf: "application-pdf", zip: "application-zip", gz: "application-x-compressed-tar",
    tgz: "application-x-compressed-tar", xz: "application-x-xz-compressed-tar", bz2: "application-x-bzip",
    zst: "application-x-zstd-compressed-tar", "7z": "application-x-7z-compressed", rar: "application-vnd.rar",
    tar: "application-x-tar", iso: "application-x-cd-image", img: "application-x-raw-disk-image",
    rpm: "application-x-rpm", deb: "application-vnd.debian.binary-package", flatpakref: "application-vnd.flatpak.ref",
    appimage: "application-x-executable", exe: "application-x-ms-dos-executable", msi: "application-x-msi",
    sh: "application-x-shellscript", py: "text-x-python", rs: "text-rust", js: "application-javascript",
    ts: "text-x-typescript", json: "application-json", yaml: "application-x-yaml", yml: "application-x-yaml",
    toml: "application-toml", xml: "application-xml", html: "text-html", css: "text-css", sql: "application-sql",
    md: "text-markdown", txt: "text-plain", log: "text-x-log", csv: "text-csv", ics: "text-calendar",
    doc: "application-msword", docx: "application-vnd.openxmlformats-officedocument.wordprocessingml.document",
    odt: "application-vnd.oasis.opendocument.text", xls: "application-vnd.ms-excel",
    xlsx: "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ods: "application-vnd.oasis.opendocument.spreadsheet", ppt: "application-vnd.ms-powerpoint",
    pptx: "application-vnd.openxmlformats-officedocument.presentationml.presentation",
    odp: "application-vnd.oasis.opendocument.presentation", epub: "application-epub+zip",
    png: "image-png", jpg: "image-jpeg", jpeg: "image-jpeg", gif: "image-gif", webp: "image-webp",
    svg: "image-svg+xml", bmp: "image-bmp", heic: "image-heif", avif: "image-avif",
    mp3: "audio-mpeg", flac: "audio-flac", ogg: "audio-ogg", wav: "audio-x-wav", m4a: "audio-mp4",
    mp4: "video-mp4", mkv: "video-x-matroska", webm: "video-webm", mov: "video-quicktime", avi: "video-x-msvideo",
    ttf: "font-ttf", otf: "font-otf", woff2: "font-woff", torrent: "application-x-bittorrent",
    pem: "application-x-x509-ca-cert", crt: "application-x-x509-ca-cert", key: "application-pgp-keys",
};
const IMAGES = ["png", "jpg", "jpeg", "gif", "webp", "bmp", "svg"];

// by the whole name, so archive.tar.gz is a compressed tar and not just "gz"
function forFile(name, isDir) {
    if (isDir) return "folder";
    const n = (name || "").toLowerCase();
    if (/\.tar\.(gz|xz|bz2|zst)$/.test(n)) return "application-x-compressed-tar";
    const dot = n.lastIndexOf(".");
    return (dot > 0 && BY_SUFFIX[n.slice(dot + 1)]) || "unknown";
}
function isImage(suffix) { return IMAGES.indexOf((suffix || "").toLowerCase()) >= 0; }

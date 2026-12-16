"""Ion file types: archives, packages, programs, libraries, disk images, keys and the unknown.

Archives, keys and certificates in amber, packages in cyan, programs in green, disk images in blue.
An unknown file has no ion: its tile is plain metal (nothing about it is known, so nothing is lit).
The folder as a file type (inode-directory) is the places folder itself.
"""

from core import item
from items_parts import folder, page, page_item

page_item("application-x-archive", [
    "application-x-archive", "application-x-compressed-tar", "application-x-tar", "application-x-gtar", "application-zip",
    "application-x-zip", "application-x-zip-compressed", "application-x-7z-compressed", "application-x-rar",
    "application-vnd.rar", "application-x-rar-compressed", "application-gzip", "application-x-gzip", "application-x-bzip",
    "application-x-bzip2", "application-x-bzip-compressed-tar", "application-x-bzip2-compressed-tar", "application-x-xz",
    "application-x-xz-compressed-tar", "application-x-lzma", "application-x-lzma-compressed-tar", "application-x-lzip",
    "application-x-lzip-compressed-tar", "application-x-lz4", "application-x-lz4-compressed-tar", "application-zstd",
    "application-x-zstd", "application-x-zstd-compressed-tar", "application-x-compress", "application-x-tarz",
    "application-x-cpio", "application-x-cpio-compressed", "application-x-ar", "application-x-arj", "application-x-ace",
    "application-x-lha", "application-x-lzh-compressed", "application-x-lzop", "application-x-lrzip", "application-x-zoo",
    "application-x-arc", "application-x-tzo", "application-x-stuffit", "application-x-sit", "application-x-cab",
    "application-vnd.ms-cab-compressed", "application-x-pak", "application-x-mimearchive", "application-x-xar",
    "application-x-alz", "application-x-brotli", "application-x-source-tarball", "application-x-webarchive",
    "application-x-mac-binhex40", "application-mac-binhex40", "application-x-macbinary"], "zip", "amber")

page_item("package-x-generic", [
    "package-x-generic", "application-x-rpm", "application-x-source-rpm", "application-x-redhat-package-manager",
    "application-x-deb", "application-vnd.debian.binary-package", "application-x-debian-package", "application-vnd.flatpak",
    "application-vnd.flatpak.ref", "application-vnd.flatpak.repo", "application-x-flatpak", "application-x-flatpak-ref",
    "application-x-flatpak-repo", "application-vnd.snap", "application-x-snap", "application-vnd.android.package-archive",
    "android-package-archive", "application-vnd.android.app-bundle", "application-x-xpinstall", "application-x-xz-pkg",
    "application-x-arch-pkg", "application-x-alpine-package", "application-x-msi", "application-x-ms-msi",
    "application-vnd.openofficeorg.extension", "libreoffice-extension", "application-x-chrome-extension",
    "application-x-plasma-package", "application-x-kde-plasmoid", "application-vnd.apple.pkpass",
    "application-vnd.apple.pkpasses", "apple-vnd.apple.pkpasses", "application-x-appx", "application-x-nuget",
    "application-x-wheel+zip", "application-x-python-wheel", "application-x-gem"], "box", "cyan")

page_item("application-x-executable", [
    "application-x-executable", "application-x-elf", "application-x-pie-executable", "application-x-ms-dos-executable",
    "application-x-msdownload", "application-x-dosexec", "application-x-ms-ne-executable", "application-vnd.microsoft.portable-executable",
    "application-x-desktop", "application-x-appimage", "application-vnd.appimage", "application-x-iso9660-appimage",
    "application-x-mach-binary", "application-x-executable-binary", "application-wasm", "application-x-java-vm"], "apps", "green")
page_item("application-x-sharedlib", ["application-x-sharedlib", "application-x-object", "application-x-core",
                                      "application-x-archive-lib", "application-x-static-lib", "application-x-sharedlib-dll",
                                      "application-x-ms-dos-library", "application-x-bytecode.python",
                                      "application-x-firmware", "application-x-kernel-module", "application-x-llvm-bitcode"],
          "layers", "green")

page_item("application-x-cd-image", [
    "application-x-cd-image", "application-x-iso", "application-x-iso9660-image", "application-vnd.efi.iso",
    "application-vnd.efi.img", "application-x-compressed-iso", "application-x-apple-diskimage", "application-x-raw-disk-image",
    "application-x-raw-disk-image-xz-compressed", "application-x-qemu-disk", "application-x-vdi-disk", "application-x-vhd-disk",
    "application-x-vhdx-disk", "application-x-vmdk-disk", "application-x-virtualbox-vdi", "application-x-virtualbox-vhd",
    "application-x-virtualbox-vmdk", "application-x-virtualbox-ova", "application-x-virtualbox-ovf",
    "application-x-virtualbox-vbox", "application-x-virtualbox-vbox-extpack", "virtualbox-hdd", "virtualbox-ova",
    "virtualbox-ovf", "virtualbox-vbox", "virtualbox-vbox-extpack", "virtualbox-vdi", "virtualbox-vhd", "virtualbox-vmdk",
    "application-x-ms-wim", "application-vnd.squashfs", "application-x-squashfs", "application-x-cue", "application-x-k3b",
    "application-x-cdrdao-toc", "application-x-nrg", "application-x-gamecube-iso-image", "application-x-sega-cd-iso",
    "application-x-ole-storage"], "disc", "blue")

page_item("application-x-pem-key", [
    "application-x-pem-key", "application-pgp-keys", "application-x-pgp-keys", "application-pkcs8", "application-x-pkcs8",
    "application-x-ssh-key", "application-x-gnupg-keyring", "application-vnd.kde.kleopatra.keygroup", "application-x-kgpg",
    "application-x-keepass2", "application-x-keepassxc", "application-x-java-jce-keystore", "application-pgp",
    "application-x-pkcs12", "application-pkcs12"], "key", "amber")
page_item("application-x-x509-ca-cert", [
    "application-x-x509-ca-cert", "application-x-x509-user-cert", "application-pkix-cert", "application-pkix-cerl",
    "application-x-pkcs7-certificates", "application-pkcs7-mime", "application-pkcs7-signature", "application-pgp-signature",
    "application-x-pkcs7-signature", "application-pkix-crl", "application-x-pem-file", "application-certificate",
    "certificate-server", "application-pkcs10", "application-x-pkcs7-certreqresp"], "seal", "amber")
page_item("application-pgp-encrypted", ["application-pgp-encrypted", "encrypted", "application-x-encrypted",
                                        "application-x-luks", "application-x-age-encrypted", "application-x-gpg-encrypted"],
          "lock", "amber")

page_item("application-x-bittorrent", ["application-x-bittorrent", "application-x-nzb", "application-x-partial-download",
                                       "application-x-kgetlist", "application-metalink+xml", "application-metalink4+xml",
                                       "application-x-xpi-download"], "download", "cyan")
page_item("application-x-trash", ["application-x-trash", "application-x-backup", "application-x-trashed"], "trash", "amber")


@item("unknown", ["unknown", "application-octet-stream", "none", "application-x-generic", "application-vnd.unknown",
                  "inode-blockdevice", "inode-chardevice", "inode-fifo", "inode-socket"], "mimetypes")
def unknown(d, small):
    page(d, small, "question", "blue", tile=d.metal(), glyph_paint=d.m["rib"])


@item("inode-directory", ["inode-directory", "inode-mount-point", "x-directory-normal", "x-directory-normal-home"], "mimetypes")
def directory(d, small):
    folder(d, small)

"""Ion file types: images, audio, video, subtitles, fonts, 3D models and games.

Images and video in red, audio in cyan, fonts in blue, 3D models in amber, game images in green.
"""

from items_parts import page_item

IMAGE = ["image-x-generic", "image-png", "image-jpeg", "image-jpg", "image-gif", "image-bmp", "image-x-bmp", "image-x-ms-bmp",
         "image-x-win-bitmap", "image-x-win-bmp", "image-tiff", "image-webp", "image-avif", "image-heif", "image-heic",
         "image-jxl", "image-jp2", "image-jpeg2000", "image-jpx", "image-x-icon", "image-x-ico", "image-ico",
         "image-vnd.microsoft.icon", "image-x-tga", "image-x-portable-bitmap", "image-x-portable-graymap",
         "image-x-portable-pixmap", "image-x-portable-anymap", "image-x-xbitmap", "image-x-xpixmap", "image-x-pcx",
         "image-x-wmf", "image-wmf", "image-x-emf", "image-emf", "application-x-wmf", "image-x-psd", "image-vnd.adobe.photoshop",
         "image-x-psdimage-x-psd", "image-x-xcf", "image-x-compressed-xcf", "image-openraster", "image-x-krita",
         "application-x-krita", "image-x-adobe-dng", "image-x-dcraw", "image-x-canon-cr2", "image-x-canon-cr3",
         "image-x-canon-crw", "image-x-nikon-nef", "image-x-sony-arw", "image-x-fuji-raf", "image-x-olympus-orf",
         "image-x-panasonic-rw2", "image-x-pentax-pef", "image-x-exr", "image-x-hdr", "image-vnd.radiance", "image-qoi",
         "image-x-qoi", "image-x-vnd.trolltech.qpicture", "image-x-sgi", "image-x-sun-raster", "image-ktx", "image-ktx2",
         "image-astc", "image-dds", "image-x-dds", "application-dicom", "image-x-photo-cd", "image-apng", "image-vnd.mozilla.apng",
         "image-x-apple-ios-png", "image-x-xwindowdump", "image-fits", "application-vnd.iccprofile"]
page_item("image-x-generic", IMAGE, "picture", "red")

AUDIO = ["audio-x-generic", "audio-mpeg", "audio-mp3", "audio-x-mp3", "audio-x-mpeg", "audio-mp2", "audio-x-mp2",
         "audio-mp4", "audio-m4a", "audio-x-m4a", "audio-x-m4b", "audio-aac", "audio-x-aac", "audio-ac3", "audio-eac3",
         "audio-flac", "audio-x-flac", "audio-x-flac+ogg", "audio-ogg", "audio-x-vorbis+ogg", "audio-x-opus+ogg", "audio-opus",
         "audio-x-speex+ogg", "audio-x-speex", "audio-wav", "audio-x-wav", "audio-vnd.wave", "audio-x-aiff", "audio-aiff",
         "audio-x-ape", "audio-x-monkey", "audio-x-wavpack", "audio-x-ms-wma", "audio-x-tta", "audio-x-adpcm", "audio-amr",
         "audio-basic", "audio-x-musepack", "audio-x-matroska", "audio-webm", "audio-midi", "audio-x-midi", "audio-prs.sid",
         "audio-x-mod", "audio-x-it", "audio-x-s3m", "audio-x-xm", "audio-x-stm", "audio-x-mo3", "audio-x-dts",
         "audio-vnd.rn-realaudio", "audio-vnd.rn-realvideo", "audio-vn.rn-realmedia", "audio-x-pn-realaudio", "audio-x-mpegurl",
         "audio-mpegurl", "audio-x-scpls", "audio-x-ms-asx", "application-vnd.apple.mpegurl", "application-xspf+xml",
         "audio-x-iriver-pla", "application-ogg", "application-x-ogg", "audiobook", "application-x-cda",
         "application-x-audacity-project", "application-x-audacity-project+sqlite3", "application-x-ardour",
         "application-x-lmms-project", "application-x-musescore", "application-x-musescore+xml"]
page_item("audio-x-generic", AUDIO, "note", "cyan")

VIDEO = ["video-x-generic", "video-mp4", "video-x-m4v", "video-mpeg", "video-x-mpeg", "video-x-mpeg2", "video-mp2t",
         "video-webm", "video-x-matroska", "video-x-matroska-3d", "video-ogg", "video-x-ogm+ogg", "video-x-theora+ogg",
         "video-x-msvideo", "video-avi", "video-x-avi", "video-quicktime", "video-x-flv", "video-x-flic", "video-x-ms-wmv",
         "video-x-wmv", "video-x-ms-asf", "video-x-ms-wmp", "video-3gpp", "video-3gpp2", "video-dv", "video-x-anim",
         "video-x-mng", "video-vivo", "video-vnd.rn-realvideo", "video-wavelet", "video-x-javafx", "video-x-nsv",
         "video-x-google-vlc-plugin", "video-vnd.mpegurl", "video-mlt-playlist", "application-x-flash-video",
         "application-vnd.rn-realmedia", "application-vnd.rn-realmedia-vbr", "application-x-shockwave-flash",
         "application-x-mplayer2", "application-mxf", "application-x-matroska", "application-x-kdenlive",
         "application-x-kdenlivetitle", "application-x-shotcut", "application-x-openshot", "uri-mms", "uri-mmst", "uri-mmsu",
         "uri-pnm", "uri-rtspt", "uri-rtspu", "video-h264", "video-h265", "video-av1"]
page_item("video-x-generic", VIDEO, "play", "red")

page_item("application-x-subrip", ["application-x-subrip", "application-x-srt", "text-x-srt", "application-x-srtrip",
                                   "text-x-ssa", "text-x-ass", "text-x-microdvd", "text-x-mpsub", "text-x-subviewer",
                                   "text-vtt", "application-x-sami", "text-x-sami", "application-x-subtitle",
                                   "application-ttml+xml", "text-x-mpl2", "application-x-sub"], "caption", "red")

page_item("font-x-generic", ["font-x-generic", "font-ttf", "font-otf", "font-woff", "font-woff2", "font-collection",
                             "font-sfnt", "application-x-font-ttf", "application-x-font-otf", "application-x-font-type1",
                             "application-x-font-afm", "application-x-font-bdf", "application-x-font-pcf",
                             "application-x-font-snf", "application-x-font-ttx", "application-x-font-woff",
                             "application-x-font-pcf-compressed", "application-x-font-dos", "application-x-font-libgrx",
                             "application-x-font-linux-psf", "application-x-font-speedo", "application-x-font-tex",
                             "application-x-font-tex-tfm", "application-x-font-vfont", "application-vnd.ms-fontobject",
                             "fonts-package"], "font", "blue")

page_item("application-x-blender", ["application-x-blender", "model-stl", "model-obj", "model-gltf+json", "model-gltf-binary",
                                    "model-3mf", "model-x-ply", "model-vrml", "model-iges", "model-step", "application-x-3ds",
                                    "image-x-3ds", "application-vnd.ms-3mfdocument", "application-x-freecad",
                                    "application-x-extension-fcstd", "application-x-openscad", "application-sla",
                                    "application-x-gcode", "text-x-gcode"], "cube", "amber")

page_item("application-x-nes-rom", ["application-x-nes-rom", "application-x-snes-rom", "application-vnd.nintendo.snes.rom",
                                    "application-x-gameboy-rom", "application-x-gameboy-color-rom", "application-x-gba-rom",
                                    "application-x-n64-rom", "application-x-nintendo-ds-rom", "application-x-gamecube-rom",
                                    "application-x-wii-rom", "application-x-genesis-rom", "application-x-sms-rom",
                                    "application-x-gamegear-rom", "application-x-pc-engine-rom", "application-x-atari-2600-rom",
                                    "application-x-atari-7800-rom", "application-x-lynx-rom", "application-x-neo-geo-pocket-rom",
                                    "application-x-virtual-boy-rom", "application-x-wonderswan-rom", "application-x-saturn-rom",
                                    "application-x-sega-cd-rom", "application-x-ps1-rom", "application-x-psp-rom",
                                    "application-x-n64-rom-big-endian"], "gamepad", "green")

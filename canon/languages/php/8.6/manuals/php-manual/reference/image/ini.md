<!-- Source: PHP Documentation, php/doc-en, reference/image/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [gd.jpeg_ignore_warning](#ini.gd.jpeg-ignore-warning) | "1" | `INI_ALL` |  |

Image Configure Options

`gd.jpeg_ignore_warning` `bool`  
Ignore warnings (but not errors) created by libjpeg(-turbo).

| Version | Description |
|----|----|
| 7.1.0 | The default of gd.jpeg_ignore_warning has been changed from 0 to 1. |

Changelog for `gd.jpeg_ignore_warning`

See also the [exif](#exif.configuration) configuration directives.

> [!WARNING]
> Image functions are very memory intensive. Be sure to set [memory_limit](#ini.memory-limit) high enough, if you are using the bundled version of the GD library.

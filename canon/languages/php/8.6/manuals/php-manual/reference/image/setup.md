<!-- Source: PHP Documentation, php/doc-en, reference/image/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

If you have the GD library (available at <https://libgd.github.io>) you will also be able to create and manipulate images.

The format of images you are able to manipulate depend on the version of GD you install, and any other libraries GD might need to access those image formats.

> [!NOTE]
> libgd-2.1.0 or higher is required. Alternatively, use the bundled GD library that ships with PHP.

> [!NOTE]
> The GD library requires zlib \>= 1.2.0.4.

You may wish to enhance GD to handle more image formats.

| Image format | Library to download | Notes |
|----|----|----|
| `gif` |  |  |
| `avif` |  |  |
| `jpeg` | <https://www.ijg.org/> | When building the jpeg library (prior to building PHP) you must use the `--enable-shared` option in the configure step. If you do not, you will receive an error saying `libjpeg.(a|so) not found` when you get to the configure step of building PHP. |
| `png` | <https://www.libpng.org/pub/png/libpng.html> |  |
| `xpm` | <https://www.ibiblio.org/pub/Linux/libs/X/!INDEX.html> | It's likely you have this library already available, if your system has an installed X-Environment. |
| `webp` |  |  |

Supported image formats

You may wish to enhance GD to deal with different fonts. The [FreeType 2](https://www.freetype.org/) library is supported.

## Resource Types

This extension defines the following resource types:

| Name | Description | Notes |
|----|----|----|
| `gd` | Image resource, used by functions like `imagecreatefrompng` | Prior to PHP 8.0.0 |
| `gd font` | Font resource internally created by `imageloadfont` | Prior to PHP 8.1.0 |

List of resource types in GD

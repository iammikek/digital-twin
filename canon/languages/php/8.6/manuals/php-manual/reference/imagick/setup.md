<!-- Source: PHP Documentation, php/doc-en, reference/imagick/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

### Installation requirements on non-Windows platforms

ImageMagick \>= 6.2.4 is required. The amount of file formats supported by Imagick depends entirely upon the amount of formats supported by your ImageMagick installation. For example, Imagemagick requires ghostscript to conduct PDF operations.

## Installation

<https://pecl.php.net/package/imagick>.

> [!NOTE]
> The official name of this extension is *imagick*.

Windows users can download prebuilt DLL from the [PECL](https://pecl.php.net/package/imagick) website. These packages already contain the extension DLL (`php_imagick.dll`) which needs to be put into the [extension_dir](#ini.extension-dir). They also contain the ImageMagick DLLs, which need to be put somewhere in the `PATH`. As of Imagick 3.6.0, they also contain XML configuration files in `config`; to use these instead of the built-in defaults, they need to put into `%USERPROFILE%/.config/ImageMagick`, or alternatively in the path given by the environment variable `MAGICK_CONFIGURE_PATH`. Refer to the [ImageMagick configuration files documentation](https://www.imagemagick.org/script/resources.php) for further details.

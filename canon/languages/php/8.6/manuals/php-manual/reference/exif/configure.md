<!-- Source: PHP Documentation, php/doc-en, reference/exif/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

To enable exif-support configure PHP with `--enable-exif`

Windows users must enable both the `php_mbstring.dll` and `php_exif.dll` DLL's in `php.ini`. The `php_mbstring.dll` DLL must be loaded *before* the `php_exif.dll` DLL so adjust your `php.ini` accordingly.

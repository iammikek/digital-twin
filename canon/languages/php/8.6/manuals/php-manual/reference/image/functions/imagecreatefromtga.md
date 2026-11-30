<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromtga.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromtga

# Description

    GdImage imagecreatefromtga(string $filename)

`imagecreatefromtga` returns an image object representing the image obtained from the given filename.

# Parameters

`filename`  
Path to the Truevision TGA image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagealphachannel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageAlphaChannel

Checks if the image has an alpha channel

# Description

    bool Imagick::getImageAlphaChannel()

Returns whether the image has an alpha channel.

# Parameters

# Return Values

Returns `true` if the image has an alpha channel value and `false` if not, i.e. the image is RGB rather than RGBA or CMYK rather than CMYKA.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL imagick 3.6.0 | Returns a `bool` now; previously, an `int` was returned. |

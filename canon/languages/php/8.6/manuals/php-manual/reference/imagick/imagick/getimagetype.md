<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagetype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageType

Gets the image type

# Description

    int Imagick::getImageType()

Returns the type of the image, derived from its colorspace, its storage class and whether it carries an alpha channel. The pixels themselves are not examined, so the value reflects how the image is currently held rather than the smallest type it could be reduced to.

# Parameters

# Return Values

Returns one of the following [`imagick::IMGTYPE_*`](#imagick.constants.imagetype) constants. `imagick::IMGTYPE_UNDEFINED` and `imagick::IMGTYPE_OPTIMIZE` are never returned.

- [`imagick::IMGTYPE_BILEVEL`](#imagick.constants.imgtype-bilevel)

- [`imagick::IMGTYPE_GRAYSCALE`](#imagick.constants.imgtype-grayscale)

- [`imagick::IMGTYPE_GRAYSCALEMATTE`](#imagick.constants.imgtype-grayscalematte)

- [`imagick::IMGTYPE_PALETTE`](#imagick.constants.imgtype-palette)

- [`imagick::IMGTYPE_PALETTEMATTE`](#imagick.constants.imgtype-palettematte)

- [`imagick::IMGTYPE_TRUECOLOR`](#imagick.constants.imgtype-truecolor)

- [`imagick::IMGTYPE_TRUECOLORMATTE`](#imagick.constants.imgtype-truecolormatte)

- [`imagick::IMGTYPE_COLORSEPARATION`](#imagick.constants.imgtype-colorseparation)

- [`imagick::IMGTYPE_COLORSEPARATIONMATTE`](#imagick.constants.imgtype-colorseparationmatte)

# Errors/Exceptions

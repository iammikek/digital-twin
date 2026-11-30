<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimagetype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageType

Sets the image type

# Description

    bool Imagick::setImageType(int $image_type)

Converts the image to the given type, which combines a color model with the presence or absence of an alpha channel. Depending on the type, this may change the colorspace, quantize the colors, or change whether the image has an alpha channel.

Imagick::setImageType modifies the image itself. To set the type that subsequent images are written with instead, use Imagick::setType.

# Parameters

`image_type`  
One of the [`imagick::IMGTYPE_*`](#imagick.constants.imagetype) constants. `imagick::IMGTYPE_UNDEFINED` and `imagick::IMGTYPE_OPTIMIZE` convert nothing, but are still recorded on the image.

# Return Values

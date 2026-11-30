<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/settype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setType

Sets the image type attribute

# Description

    bool Imagick::setType(int $image_type)

Sets the image type applied to images written subsequently. To convert the current image instead, use Imagick::setImageType.

# Parameters

`image_type`  
One of the [`imagick::IMGTYPE_*`](#imagick.constants.imagetype) constants.

# Return Values

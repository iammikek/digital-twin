<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagesblob.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImagesBlob

Returns all image sequences as a blob

# Description

    string Imagick::getImagesBlob()

Implements direct to memory image formats. It returns all image sequences as a string. The format of the image determines the format of the returned blob (GIF, JPEG, PNG, etc.). To return a different image format, use Imagick::setImageFormat().

# Parameters

# Return Values

Returns a string containing the images. On failure, throws ImagickException.

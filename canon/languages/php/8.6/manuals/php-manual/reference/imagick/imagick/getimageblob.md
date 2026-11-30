<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimageblob.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageBlob

Returns the image sequence as a blob

# Description

    string Imagick::getImageBlob()

Implements direct to memory image formats. It returns the image sequence as a string. The format of the image determines the format of the returned blob (GIF, JPEG, PNG, etc.). To return a different image format, use Imagick::setImageFormat().

# Parameters

# Return Values

Returns a string containing the image.

# Errors/Exceptions

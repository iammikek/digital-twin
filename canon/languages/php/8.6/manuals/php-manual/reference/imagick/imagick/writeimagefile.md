<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/writeimagefile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::writeImageFile

Writes an image to a filehandle

# Description

    bool Imagick::writeImageFile(resource $filehandle, [string $format])

Writes the image sequence to an open filehandle. The handle must be opened with for example fopen.

# Parameters

`filehandle`  
Filehandle where to write the image.

`format`  
The image format. The list of valid format specifiers depends on the compiled feature set of ImageMagick, and can be queried at runtime via Imagick::queryFormats.

# Return Values

# See Also

Imagick::queryFormats

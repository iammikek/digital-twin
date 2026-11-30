<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/writeimagesfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::writeImagesFile

Writes frames to a filehandle

# Description

    bool Imagick::writeImagesFile(resource $filehandle, [string $format])

Writes all image frames into an open filehandle. This method can be used to write animated gifs or other multiframe images into open filehandle.

# Parameters

`filehandle`  
Filehandle where to write the images.

`format`  
The image format. The list of valid format specifiers depends on the compiled feature set of ImageMagick, and can be queried at runtime via Imagick::queryFormats.

# Return Values

# See Also

Imagick::queryFormats

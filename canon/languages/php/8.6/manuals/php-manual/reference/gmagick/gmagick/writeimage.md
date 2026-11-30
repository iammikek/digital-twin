<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/writeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::writeimage

Writes an image to the specified filename

# Description

    Gmagick Gmagick::writeimage(string $filename, [bool $all_frames = false])

Writes an image to the specified filename. If the filename parameter is `null`, the image is written to the filename set by Gmagick::readimage or Gmagick::setimagefilename.

# Parameters

`filename`  
The image filename.

# Return Values

The `Gmagick` object.

# Errors/Exceptions

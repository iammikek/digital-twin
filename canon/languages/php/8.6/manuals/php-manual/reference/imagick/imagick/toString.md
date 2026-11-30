<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/toString.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::\_\_toString

Returns the image as a string

# Description

    string Imagick::__toString()

Returns the current image as string. This will only return a single image; it should not be used for Imagick objects that contain multiple images e.g. an animated GIF or PDF with multiple pages.

# Parameters

# Return Values

Returns the string content on success or an empty string on failure.

# See Also

Imagick::getImageBlob

Imagick::getImagesBlob

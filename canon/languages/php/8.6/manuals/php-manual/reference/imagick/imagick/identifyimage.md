<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/identifyimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::identifyImage

Identifies an image and fetches attributes

# Description

    array Imagick::identifyImage([bool $appendRawOutput = false])

Identifies an image and returns the attributes. Attributes include the image width, height, size, and others.

# Parameters

`appendRawOutput`  
If `true` then the raw output is appended to the array.

# Return Values

Identifies an image and returns the attributes. Attributes include the image width, height, size, and others.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Example Result Format

</div>

    Array
    (
        [imageName] => /some/path/image.jpg
        [format] => JPEG (Joint Photographic Experts Group JFIF format)
        [geometry] => Array
            (
                [width] => 90
                [height] => 90
            )

        [type] => TrueColor
        [colorSpace] => RGB
        [resolution] => Array
            (
                [x] => 300
                [y] => 300
            )

        [units] => PixelsPerInch
        [fileSize] => 1.88672kb
        [compression] => JPEG
        [signature] => 9a6dc8f604f97d0d691c0286176ddf992e188f0bebba98494b2146ee2d7118da
    )

       

</div>

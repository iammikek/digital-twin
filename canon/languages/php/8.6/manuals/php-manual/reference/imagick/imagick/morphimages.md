<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/morphimages.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::morphImages

Method morphs a set of images

# Description

    Imagick Imagick::morphImages(int $number_frames)

Method morphs a set of images. Both the image pixels and size are linearly interpolated to give the appearance of a meta-morphosis from one image to the next.

# Parameters

`number_frames`  
The number of in-between images to generate.

# Return Values

This method returns a new Imagick object on success.

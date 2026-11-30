<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::count

Get the number of images

# Description

    int Imagick::count([int $mode = 0])

Returns the number of images.

# Parameters

`mode`  
An unused argument. Currently there is a non-particularly well defined feature in PHP where calling count() on a countable object might (or might not) require this method to accept a parameter. This parameter is here to be conformant with the interface of countable, even though the param is not used.

# Return Values

Returns the number of images.

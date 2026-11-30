<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/pingimagefile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::pingImageFile

Get basic image attributes in a lightweight manner

# Description

    bool Imagick::pingImageFile(resource $filehandle, [string $fileName])

This method can be used to query image width, height, size, and format without reading the whole image to memory.

# Parameters

`filehandle`  
An open filehandle to the image.

`fileName`  
Optional filename for this image.

# Return Values

# Examples

<div class="example">

<div class="title">

Using `Imagick::pingImageFile`

</div>

Opening a remote location

```
<?php
/* fopen a remote location */
$fp = fopen("http://example.com/test.jpg");

/* create new imagick object */
$im = new Imagick();

/* pass the handle to imagick */
$im->pingImageFile($fp);
?>

    
```

</div>

# See Also

`Imagick::pingImage`, `Imagick::pingImageBlob`, `Imagick::readImage`, `Imagick::readImageBlob`, `Imagick::readImageFile`

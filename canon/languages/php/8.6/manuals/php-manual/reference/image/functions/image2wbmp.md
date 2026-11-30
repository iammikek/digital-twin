<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/image2wbmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

image2wbmp

# Description

    bool image2wbmp(resource $image, [string $filename], [int $foreground])

`image2wbmp` outputs or save a WBMP version of the given `image`.

# Parameters

`image`  
An image resource, returned by one of the image creation functions, such as `imagecreatetruecolor`.

`filename`  
Path to the saved file. If not given, the raw image stream will be output directly.

`foreground`  
You can set the foreground color with this parameter by setting an identifier obtained from `imagecolorallocate`. The default foreground color is black.

# Return Values

# Examples

<div class="example">

<div class="title">

`image2wbmp` example

</div>

```
<?php
$file = 'php.png';
$image = imagecreatefrompng($file);

header('Content-Type: ' . image_type_to_mime_type(IMAGETYPE_WBMP));
image2wbmp($image); // output the stream directly
?>

    
```

</div>

# See Also

imagewbmp

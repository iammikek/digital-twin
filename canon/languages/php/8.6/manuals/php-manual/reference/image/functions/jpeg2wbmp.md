<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/jpeg2wbmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

jpeg2wbmp

Convert JPEG image file to WBMP image file

# Description

    bool jpeg2wbmp(string $jpegname, string $wbmpname, int $dest_height, int $dest_width, int $threshold)

Converts a JPEG file into a WBMP file.

# Parameters

`jpegname`  
Path to JPEG file.

`wbmpname`  
Path to destination WBMP file.

`dest_height`  
Destination image height.

`dest_width`  
Destination image width.

`threshold`  
Threshold value, between 0 and 8 (inclusive).

# Return Values

# Examples

<div class="example">

<div class="title">

`jpeg2wbmp` example

</div>

```
<?php
// Path to the target jpeg
$path = './test.jpg';

// Get the image sizes
$image = getimagesize($path);

// Convert image
jpeg2wbmp($path, './test.wbmp', $image[1], $image[0], 5);
?>

    
```

</div>

# See Also

png2wbmp

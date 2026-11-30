<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/png2wbmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

png2wbmp

Convert PNG image file to WBMP image file

# Description

    bool png2wbmp(string $pngname, string $wbmpname, int $dest_height, int $dest_width, int $threshold)

Converts a PNG file into a WBMP file.

# Parameters

`pngname`  
Path to PNG file.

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

`png2wbmp` example

</div>

```
<?php
// Path to the target png
$path = './test.png';

// Get the image sizes
$image = getimagesize($path);

// Convert image
png2wbmp($path, './test.wbmp', $image[1], $image[0], 7);
?>

    
```

</div>

# See Also

jpeg2wbmp

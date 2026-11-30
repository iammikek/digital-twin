<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagesx.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagesx

Get image width

# Description

    int imagesx(GdImage $image)

Returns the width of the given `image` object.

# Parameters

# Return Values

Return the width of the `image`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagesx`

</div>

```
<?php

// create a 300*200 image
$img = imagecreatetruecolor(300, 200);

echo imagesx($img); // 300

?>

    
```

</div>

# See Also

imagecreatetruecolor

getimagesize

imagesy

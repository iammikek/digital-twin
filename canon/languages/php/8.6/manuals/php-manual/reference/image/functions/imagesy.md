<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagesy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagesy

Get image height

# Description

    int imagesy(GdImage $image)

Returns the height of the given `image` object.

# Parameters

# Return Values

Return the height of the `image`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagesy`

</div>

```
<?php

// create a 300*200 image
$img = imagecreatetruecolor(300, 200);

echo imagesy($img); // 200

?>

    
```

</div>

# See Also

imagecreatetruecolor

getimagesize

imagesx

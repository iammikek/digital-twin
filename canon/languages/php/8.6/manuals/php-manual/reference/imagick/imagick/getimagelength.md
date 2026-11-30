<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagelength.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageLength

Returns the image length in bytes

# Description

    int Imagick::getImageLength()

Returns the image length in bytes

# Parameters

# Return Values

Returns an int containing the current image size.

# Examples

<div class="example">

<div class="title">

Using `Imagick::getImageLength`:

</div>

Getting image length in bytes

```
<?php
$image = new Imagick('test.jpg');
echo $image->getImageLength() . ' bytes';
?>

    
```

</div>

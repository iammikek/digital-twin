<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/setcompressionquality.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::setCompressionQuality

Sets the object's default compression quality

# Description

    Gmagick Gmagick::setCompressionQuality(int $quality)

Sets the object's default compression quality.

# Parameters

`quality`  
The GraphicsMagick default value is 75.

# Return Values

The `Gmagick` object.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Gmagick::setCompressionQuality`

</div>

```
     
<?php
$gm = new Gmagick();
$gm->read("magick:rose");
$gm->setCompressionQuality(2);
?>

     
```

</div>

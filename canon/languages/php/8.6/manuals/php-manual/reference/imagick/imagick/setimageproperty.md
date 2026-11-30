<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageProperty

Sets an image property

# Description

    bool Imagick::setImageProperty(string $name, string $value)

Sets a named property to the image.

# Parameters

`name`  

`value`  

# Return Values

# Examples

<div class="example">

<div class="title">

Using `Imagick::setImageProperty`:

</div>

Setting and getting image properties

```
<?php
$image = new Imagick();
$image->newImage(300, 200, "black");

$image->setImageProperty('Exif:Make', 'Imagick');
echo $image->getImageProperty('Exif:Make');
?>

    
```

</div>

# See Also

`Imagick::getImageProperty`

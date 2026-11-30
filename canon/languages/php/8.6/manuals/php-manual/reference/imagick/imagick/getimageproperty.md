<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimageproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageProperty

Returns the named image property

# Description

    string Imagick::getImageProperty(string $name)

Returns the named image property.

# Parameters

`name`  
name of the property (for example Exif:DateTime)

# Return Values

Returns a string containing the image property, false if a property with the given name does not exist.

# Examples

<div class="example">

<div class="title">

Using `Imagick::getImageProperty`:

</div>

Setting and getting image property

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

`Imagick::setImageProperty`

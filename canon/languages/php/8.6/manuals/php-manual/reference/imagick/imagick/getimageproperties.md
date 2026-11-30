<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimageproperties.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageProperties

Returns the image properties

# Description

    array Imagick::getImageProperties([string $pattern = "*"], [bool $include_values = true])

Returns all associated properties that match the pattern. If `false` is passed as second parameter only the property names are returned.

# Parameters

`pattern`  
The pattern for property names.

`include_values`  
Whether to return only property names. If `false` then only property names will be returned.

# Return Values

Returns an array containing the image properties or property names.

# Examples

<div class="example">

<div class="title">

Using `Imagick::getImageProperties`:

</div>

An example of extracting EXIF information.

```
<?php

/* Create the object */
$im = new imagick("/path/to/example.jpg");

/* Get the EXIF information */
$exifArray = $im->getImageProperties("exif:*");

/* Loop through the EXIF properties */
foreach ($exifArray as $name => $property)
{
    echo "{$name} => {$property}<br />\n"; 
}

?>

    
```

</div>

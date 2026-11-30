<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/clone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::clone

Makes an exact copy of the Imagick object

# Description

    Imagick Imagick::clone()

Makes an exact copy of the Imagick object.

> [!WARNING]
> This function has been *DEPRECATED* as of imagick 3.1.0 in favour of using the [clone](#language.oop5.cloning) keyword.

# Parameters

# Return Values

A copy of the Imagick object is returned.

# Changelog

| Version | Description |
|----|----|
| PECL imagick 3.1.0 | The method was deprecated in favour of the [clone](#language.oop5.cloning) keyword. |

# Examples

<div class="example">

<div class="title">

Imagick object cloning in different versions of imagick

</div>

```
<?php
// Cloning an Imagick object in imagick 2.x and 3.0:
$newImage = $image->clone();

// Cloning an Imagick object from 3.1.0 on:
$newImage = clone $image;
?>

    
```

</div>

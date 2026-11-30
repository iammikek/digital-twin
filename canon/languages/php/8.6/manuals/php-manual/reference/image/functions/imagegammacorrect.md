<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagegammacorrect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagegammacorrect

Apply a gamma correction to a GD image

# Description

    true imagegammacorrect(GdImage $image, float $input_gamma, float $output_gamma)

Applies gamma correction to the given gd `image` given an input and an output gamma.

# Parameters

`input_gamma`  
The input gamma.

`output_gamma`  
The output gamma.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagegammacorrect` usage

</div>

```
<?php
// Create image instance
$im = imagecreatefromgif('php.gif');

// Correct gamma, out = 1.537
imagegammacorrect($im, 1.0, 1.537);

// Save
imagegif($im, './php_gamma_corrected.gif');
?>

    
```

</div>

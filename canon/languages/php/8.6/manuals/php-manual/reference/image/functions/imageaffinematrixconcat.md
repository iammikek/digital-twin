<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageaffinematrixconcat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageaffinematrixconcat

Concatenate two affine transformation matrices

# Description

    array imageaffinematrixconcat(array $matrix1, array $matrix2)

Returns the concatenation of two affine transformation matrices, what is useful if multiple transformations should be applied to the same image in one go.

# Parameters

`matrix1`  
An affine transformation matrix (an array with keys `0` to `5` and float values).

`matrix2`  
An affine transformation matrix (an array with keys `0` to `5` and float values).

# Return Values

An affine transformation matrix (an array with keys `0` to `5` and float values) .

# Examples

<div class="example">

<div class="title">

`imageaffinematrixconcat` example

</div>

```
<?php
$m1 = imageaffinematrixget(IMG_AFFINE_TRANSLATE, array('x' => 2, 'y' => 3));
$m2 = imageaffinematrixget(IMG_AFFINE_SCALE, array('x' => 4, 'y' => 5));
$matrix = imageaffinematrixconcat($m1, $m2);
print_r($matrix);
?>

    
```

    Array
    (
        [0] => 4
        [1] => 0
        [2] => 0
        [3] => 5
        [4] => 8
        [5] => 15
    )

        

</div>

# See Also

imageaffine

imageaffinematrixget

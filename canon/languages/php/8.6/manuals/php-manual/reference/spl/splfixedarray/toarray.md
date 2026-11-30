<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::toArray

Returns a PHP array from the fixed array

# Description

    array SplFixedArray::toArray()

Returns a PHP array from the fixed array.

# Parameters

# Return Values

Returns a PHP `array`, similar to the fixed array.

# Examples

<div class="example">

<div class="title">

`SplFixedArray::toArray` example

</div>

```
<?php
$fa = new SplFixedArray(3);
$fa[0] = 0;
$fa[2] = 2;
var_dump($fa->toArray());
?>

    
```

    array(3) {
      [0]=>
      int(0)
      [1]=>
      NULL
      [2]=>
      int(2)
    }

        

</div>

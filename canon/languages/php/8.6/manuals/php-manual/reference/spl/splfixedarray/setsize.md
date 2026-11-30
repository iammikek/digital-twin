<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/setsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::setSize

Change the size of an array

# Description

    true SplFixedArray::setSize(int $size)

Change the size of an array to the new size of `size`. If `size` is less than the current array size, any values after the new size will be discarded. If `size` is greater than the current array size, the array will be padded with `null` values.

# Parameters

`size`  
The new array size. This should be a value between `0` and `PHP_INT_MAX`.

# Return Values

# Errors/Exceptions

Throws ValueError when `size` is less than zero.

# Changelog

| Version | Description                                                  |
|---------|--------------------------------------------------------------|
| 8.4.0   | SplFixedArray::setSize now has a tentative return of `true`. |

# Examples

<div class="example">

<div class="title">

`SplFixedArray::setSize` example

</div>

```
<?php
   $array = new SplFixedArray(5);
   echo $array->getSize()."\n";
   $array->setSize(10);
   echo $array->getSize()."\n";
?>

    
```

    5
    10

        

</div>

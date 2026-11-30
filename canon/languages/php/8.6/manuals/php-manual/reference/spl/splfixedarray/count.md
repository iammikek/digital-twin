<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::count

Returns the size of the array

# Description

    int SplFixedArray::count()

Returns the size of the array.

# Parameters

# Return Values

Returns the size of the array.

# Examples

<div class="example">

<div class="title">

SplFixedArray::count example

</div>

```
<?php
$array = new SplFixedArray(5);
echo $array->count() . "\n";
echo count($array) . "\n";
?>

    
```

    5
    5

        

</div>

# Notes

> [!NOTE]
> This method is functionally equivalent to SplFixedArray::getSize.

> [!NOTE]
> The count of elements is always equal to the set size because all values are initially initialized with `null`.

# See Also

SplFixedArray::getSize

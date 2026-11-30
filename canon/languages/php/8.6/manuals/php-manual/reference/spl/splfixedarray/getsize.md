<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::getSize

Gets the size of the array

# Description

    int SplFixedArray::getSize()

Gets the size of the array.

# Parameters

# Return Values

Returns the size of the array, as an `int`.

# Examples

<div class="example">

<div class="title">

SplFixedArray::getSize example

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

# Notes

> [!NOTE]
> This method is functionally equivalent to SplFixedArray::count

# See Also

SplFixedArray::count

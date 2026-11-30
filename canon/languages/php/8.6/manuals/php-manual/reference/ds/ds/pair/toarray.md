<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/pair/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Pair::toArray

Converts the pair to an

array

# Description

    array Ds\Pair::toArray()

Converts the pair to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the pair.

# Examples

<div class="example">

<div class="title">

`Ds\Pair::toArray` example

</div>

```
<?php
$pair = new \Ds\Pair("a", 1);

var_dump($pair->toArray());
?>

   
```

    array(2) {
      ["key"]=>
      string(1) "a"
      ["value"]=>
      int(1)
    }

       

</div>

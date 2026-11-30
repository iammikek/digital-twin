<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/pair/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Pair::clear

Removes all values

# Description

    void Ds\Pair::clear()

Removes all values from the pair.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Pair::clear` example

</div>

```
<?php
$pair = new \Ds\Pair("a", 1);
print_r($pair);

$pair->clear();
print_r($pair);
?>

   
```

    Ds\Pair Object
    (
        [key] => a
        [value] => 1
    )
    Ds\Pair Object
    (
    )

       

</div>

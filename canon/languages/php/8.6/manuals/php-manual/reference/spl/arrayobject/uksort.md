<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/uksort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::uksort

Sort the entries by keys using a user-defined comparison function

# Description

    true ArrayObject::uksort(callable $callback)

This function sorts the keys of the entries using a user-supplied comparison function. The key to entry correlations will be maintained.

# Parameters

`callback`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ArrayObject::uksort` example

</div>

```
<?php
function cmp($a, $b) {
    $a = preg_replace('@^(a|an|the) @', '', $a);
    $b = preg_replace('@^(a|an|the) @', '', $b);
    return strcasecmp($a, $b);
}

$array = array("John" => 1, "the Earth" => 2, "an apple" => 3, "a banana" => 4);
$arrayObject = new ArrayObject($array);
$arrayObject->uksort('cmp');

foreach ($arrayObject as $key => $value) {
    echo "$key: $value\n";
}
?>

    
```

    an apple: 3
    a banana: 4
    the Earth: 2
    John: 1

        

</div>

# See Also

ArrayObject::asort, ArrayObject::ksort, ArrayObject::natsort, ArrayObject::natcasesort, ArrayObject::uasort, `uksort`

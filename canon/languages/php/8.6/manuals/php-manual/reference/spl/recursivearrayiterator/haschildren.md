<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivearrayiterator/haschildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveArrayIterator::hasChildren

Returns whether current entry is an array or an object

# Description

    bool RecursiveArrayIterator::hasChildren()

Returns whether current entry is an `array` or an `object` for which an iterator can be obtained via RecursiveArrayIterator::getChildren.

# Parameters

# Return Values

Returns `true` if the current entry is an `array` or an `object`, otherwise `false` is returned.

# Examples

<div class="example">

<div class="title">

`RecursiveArrayIterator::hasChildren` example

</div>

```
<?php
$fruits = array("a" => "lemon", "b" => "orange", array("a" => "apple", "p" => "pear"));

$iterator = new RecursiveArrayIterator($fruits);

while ($iterator->valid()) {

    // Check if there are children
    if ($iterator->hasChildren()) {
        // print all children
        foreach ($iterator->getChildren() as $key => $value) {
            echo $key . ' : ' . $value . "\n";
        }
    } else {
        echo "No children.\n";
    }

    $iterator->next();
}
?>

    
```

    No children.
    No children.
    a : apple
    p : pear


        

</div>

# See Also

`RecursiveArrayIterator::getChildren`

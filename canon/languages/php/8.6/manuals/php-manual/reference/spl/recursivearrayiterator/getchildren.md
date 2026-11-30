<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivearrayiterator/getchildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveArrayIterator::getChildren

Returns an iterator for the current entry if it is an

array

or an

object

# Description

    RecursiveArrayIterator RecursiveArrayIterator::getChildren()

Returns an iterator for the current iterator entry.

# Parameters

# Return Values

An iterator for the current entry, if it is an `array` or `object`; or `null` on failure.

# Errors/Exceptions

An `InvalidArgumentException` will be thrown if the current entry does not contain an `array` or an `object`.

# Examples

<div class="example">

<div class="title">

`RecursiveArrayIterator::getChildren` example

</div>

```
<?php
$fruits = array("a" => "lemon", "b" => "orange", array("a" => "apple", "p" => "pear"));

$iterator = new RecursiveArrayIterator($fruits);

while ($iterator->valid()) {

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

`RecursiveArrayIterator::hasChildren`

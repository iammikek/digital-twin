<!-- Source: PHP Documentation, php/doc-en, reference/spl/filteriterator/accept.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilterIterator::accept

Check whether the current element of the iterator is acceptable

# Description

    bool FilterIterator::accept()

Returns whether the current element of the iterator is acceptable through this filter.

# Parameters

# Return Values

`true` if the current element is acceptable, otherwise `false`.

# Examples

<div class="example">

<div class="title">

`FilterIterator::accept` example

</div>

```
<?php
// This iterator filters all values with less than 10 characters
class LengthFilterIterator extends FilterIterator {

    public function accept() {
        // Only accept strings with a length of 10 and greater
        return strlen(parent::current()) >= 10;
    }

}

$arrayIterator = new ArrayIterator(array('test1', 'more than 10 characters'));
$lengthFilter = new LengthFilterIterator($arrayIterator);

foreach ($lengthFilter as $value) {
    echo $value . "\n";
}
?>

    
```

    more than 10 characters

        

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/spl/norewinditerator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NoRewindIterator::\_\_construct

Construct a NoRewindIterator

# Description

<div data-wrapper="1" role="NoRewindIterator">

public

</div>

<div data-wrapper="1" role="NoRewindIterator">

NoRewindIterator::\_\_construct

</div>

<div data-wrapper="1" role="NoRewindIterator">

Iterator

</div>

<div data-wrapper="1" role="NoRewindIterator">

iterator

</div>

Constructs a NoRewindIterator.

# Parameters

`iterator`  
The iterator being used.

# Examples

<div class="example">

<div class="title">

NoRewindIterator::\_\_construct example

</div>

The second loop does not output because the iterator is only used once, as it does not rewind.

```
<?php
$fruit = array('apple', 'banana', 'cranberry');

$arr = new ArrayObject($fruit);
$it  = new NoRewindIterator($arr->getIterator());

echo "Fruit A:\n";
foreach( $it as $item ) {
    echo $item . "\n";
}

echo "Fruit B:\n";
foreach( $it as $item ) {
    echo $item . "\n";
}
?>

    
```

    Fruit A:
    apple
    banana
    cranberry
    Fruit B:

        

</div>

# See Also

NoRewindIterator::valid

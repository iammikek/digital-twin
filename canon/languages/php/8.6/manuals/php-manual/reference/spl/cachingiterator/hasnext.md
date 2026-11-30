<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/hasnext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::hasNext

Check whether the inner iterator has a valid next element

# Description

    bool CachingIterator::hasNext()

Checks whether there is an element after the current one.

As the `CachingIterator` is one element ahead of its inner iterator, this checks whether the inner iterator is valid, which makes it possible to tell whether the current element is the last one before moving past it.

# Parameters

# Return Values

Returns `true` if there is an element after the current one, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Detecting the last element

</div>

```
<?php
$fruits = new CachingIterator(new ArrayIterator(['apple', 'banana', 'cherry']));

foreach ($fruits as $fruit) {
    echo $fruit;

    if ($fruits->hasNext()) {
        echo ', ';
    }
}
?>

   
```

    apple, banana, cherry

       

</div>

# See Also

CachingIterator::valid

CachingIterator::next

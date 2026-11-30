<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursiveregexiterator/haschildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveRegexIterator::hasChildren

Returns whether an iterator can be obtained for the current entry

# Description

    bool RecursiveRegexIterator::hasChildren()

Returns whether an iterator can be obtained for the current entry. This iterator can be obtained via RecursiveRegexIterator::getChildren.

# Parameters

# Return Values

Returns `true` if an iterator can be obtained for the current entry, otherwise returns `false`.

# Examples

<div class="example">

<div class="title">

`RecursiveRegexIterator::hasChildren` example

</div>

```
<?php
$rArrayIterator = new RecursiveArrayIterator(array('test1', array('tet3', 'test4', 'test5')));
$rRegexIterator = new RecursiveRegexIterator($rArrayIterator, '/^test/',
    RecursiveRegexIterator::ALL_MATCHES);

foreach ($rRegexIterator as $value) {
    var_dump($rRegexIterator->hasChildren());
}
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

`RecursiveRegexIterator::getChildren`

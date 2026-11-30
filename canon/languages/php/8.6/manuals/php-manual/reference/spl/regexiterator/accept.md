<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/accept.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::accept

Get accept status

# Description

    bool RegexIterator::accept()

Matches `(string)` RegexIterator::current (or RegexIterator::key if the [RegexIterator::USE_KEY](#regexiterator.constants.use-key) flag is set) against the regular expression.

# Parameters

# Return Values

`true` if a match, `false` otherwise.

# Examples

<div id="regexiterator.accept.example.basic" class="example">

<div class="title">

RegexIterator::accept example

</div>

This example shows that only items matching the regular expression are accepted.

```
<?php
$names = new ArrayIterator(array('Ann', 'Bob', 'Charlie', 'David'));
$filter = new RegexIterator($names, '/^[B-D]/');
foreach ($filter as $name) {
    echo $name . PHP_EOL;
}
?>

    
```

    Bob
    Charlie
    David

        

</div>

# See Also

[RegexIterator constants](#regexiterator.constants), RegexIterator::setFlags

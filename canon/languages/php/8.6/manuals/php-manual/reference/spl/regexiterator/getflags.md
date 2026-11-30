<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/getflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::getFlags

Get flags

# Description

    int RegexIterator::getFlags()

Returns the flags, see RegexIterator::setFlags for a list of available flags.

# Parameters

# Return Values

Returns the set flags.

# Examples

<div id="regexiterator.getflags.example.basic" class="example">

<div class="title">

RegexIterator::getFlags example

</div>

```
<?php

$test = array ('str1' => 'test 1', 'teststr2' => 'another test', 'str3' => 'test 123');

$arrayIterator = new ArrayIterator($test);
$regexIterator = new RegexIterator($arrayIterator, '/^test/');
$regexIterator->setFlags(RegexIterator::USE_KEY);

if ($regexIterator->getFlags() & RegexIterator::USE_KEY) {
    echo 'Filtering based on the array keys.';
} else {
    echo 'Filtering based on the array values.';
}
?>

    
```

    Filtering based on the array keys.

        

</div>

# See Also

RegexIterator::setFlags

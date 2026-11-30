<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/getmode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::getMode

Returns operation mode

# Description

    int RegexIterator::getMode()

Returns the operation mode, see RegexIterator::setMode for the list of operation modes.

# Parameters

# Return Values

Returns the operation mode.

# Examples

<div id="regexiterator.getmode.example.basic" class="example">

<div class="title">

RegexIterator::getMode example

</div>

```
<?php

$test = array ('str1' => 'test 1', 'teststr2' => 'another test', 'str3' => 'test 123');

$arrayIterator = new ArrayIterator($test);
$regexIterator = new RegexIterator($arrayIterator, '/^[a-z]+/', RegexIterator::GET_MATCH);

$mode = $regexIterator->getMode();
if ($mode & RegexIterator::GET_MATCH) {
    echo 'Getting the match for each item.';
} elseif ($mode & RegexIterator::ALL_MATCHES) {
    echo 'Getting all matches for each item.';
} elseif ($mode & RegexIterator::MATCH) {
    echo 'Getting each item if it matches.';
} elseif ($mode & RegexIterator::SPLIT) {
    echo 'Getting split pieces of each.';
}
?>

    
```

    Getting the match for each item.

        

</div>

# See Also

RegexIterator::setMode

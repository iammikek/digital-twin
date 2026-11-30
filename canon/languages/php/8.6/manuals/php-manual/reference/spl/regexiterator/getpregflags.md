<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/getpregflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::getPregFlags

Returns the regular expression flags

# Description

    int RegexIterator::getPregFlags()

Returns the regular expression flags, see RegexIterator::\_\_construct for the list of flags.

# Parameters

# Return Values

Returns a bitmask of the regular expression flags.

# Examples

<div id="regexiterator.getpregflags.example.basic" class="example">

<div class="title">

RegexIterator::getPregFlags example

</div>

```
<?php

$test = array ('str1' => 'test 1', 'teststr2' => 'another test', 'str3' => 'test 123');

$arrayIterator = new ArrayIterator($test);
$regexIterator = new RegexIterator($arrayIterator, '/\s/', RegexIterator::SPLIT);
$regexIterator->setPregFlags(PREG_SPLIT_NO_EMPTY | PREG_SPLIT_OFFSET_CAPTURE);

if ($regexIterator->getPregFlags() & PREG_SPLIT_NO_EMPTY) {
    echo 'Ignoring empty pieces';
} else {
    echo 'Not ignoring empty pieces';
}

?>

    
```

    Ignoring empty pieces

        

</div>

# See Also

RegexIterator::setPregFlags

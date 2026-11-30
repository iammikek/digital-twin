<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::setFlags

Sets the flags

# Description

    void RegexIterator::setFlags(int $flags)

Sets the flags.

# Parameters

`flags`  
The flags to set, a bitmask of class constants.

The available flags are listed below. The actual meanings of these flags are described in the [predefined constants](#regexiterator.constants).

| value | constant                                                   |
|-------|------------------------------------------------------------|
| 1     | [RegexIterator::USE_KEY](#regexiterator.constants.use-key) |

`RegexIterator` flags

# Return Values

# Examples

<div id="regexiterator.setflags.example.basic" class="example">

<div class="title">

RegexIterator::setFlags example

</div>

Creates a new RegexIterator that filters all entries whose key starts with '`test`'.

```
<?php
$test = array ('str1' => 'test 1', 'teststr2' => 'another test', 'str3' => 'test 123');

$arrayIterator = new ArrayIterator($test);
$regexIterator = new RegexIterator($arrayIterator, '/^test/');
$regexIterator->setFlags(RegexIterator::USE_KEY);

foreach ($regexIterator as $key => $value) {
    echo $key . ' => ' . $value . "\n";
}
?>

    
```

    teststr2 => another test

        

</div>

# See Also

RegexIterator::getFlags

<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/setmode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::setMode

Sets the operation mode

# Description

    void RegexIterator::setMode(int $mode)

Sets the operation mode.

# Parameters

`mode`  
The operation mode.

The available modes are listed below. The actual meanings of these modes are described in the [predefined constants](#regexiterator.constants).

| value | constant                                                           |
|-------|--------------------------------------------------------------------|
| 0     | [RegexIterator::MATCH](#regexiterator.constants.match)             |
| 1     | [RegexIterator::GET_MATCH](#regexiterator.constants.get-match)     |
| 2     | [RegexIterator::ALL_MATCHES](#regexiterator.constants.all-matches) |
| 3     | [RegexIterator::SPLIT](#regexiterator.constants.split)             |
| 4     | [RegexIterator::REPLACE](#regexiterator.constants.replace)         |

`RegexIterator` modes

# Return Values

# Examples

<div id="regexiterator.setmode.example.basic" class="example">

<div class="title">

RegexIterator::setMode example

</div>

```
<?php
$test = array ('str1' => 'test 1', 'test str2' => 'another test', 'str3' => 'test 123');

$arrayIterator = new ArrayIterator($test);
// Filter everything that starts with 'test ' followed by one or more numbers.
$regexIterator = new RegexIterator($arrayIterator, '/^test (\d+)/');
// Operation mode: Replace actual value with the matches
$regexIterator->setMode(RegexIterator::GET_MATCH);

foreach ($regexIterator as $key => $value) {
    // print out the matched number(s)
    echo $key . ' => ' . $value[1] . PHP_EOL;
}
?>

    
```

    str1 => 1
    str3 => 123

        

</div>

# See Also

RegexIterator::getMode

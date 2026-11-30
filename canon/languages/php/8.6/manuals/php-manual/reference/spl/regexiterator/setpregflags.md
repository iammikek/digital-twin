<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/setpregflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::setPregFlags

Sets the regular expression flags

# Description

    void RegexIterator::setPregFlags(int $pregFlags)

Sets the regular expression flags.

# Parameters

`pregFlags`  
The regular expression flags. See RegexIterator::\_\_construct for an overview of available flags.

# Return Values

# Examples

<div id="regexiterator.setpregflags.example.basic" class="example">

<div class="title">

`RegexIterator::setPregFlags` example

</div>

Creates a new RegexIterator that filters all entries with where the array key starts with 'test'.

```
<?php
$test = array ('test 1', 'another test', 'test 123');

$arrayIterator = new ArrayIterator($test);
$regexIterator = new RegexIterator($arrayIterator, '/^test/', RegexIterator::GET_MATCH);

$regexIterator->setPregFlags(PREG_OFFSET_CAPTURE);

foreach ($regexIterator as $key => $value) {
    var_dump($value);
}
?>

    
```

    array(1) {
      [0]=>
      array(2) {
        [0]=>
        string(4) "test"
        [1]=>
        int(0)
      }
    }
    array(1) {
      [0]=>
      array(2) {
        [0]=>
        string(4) "test"
        [1]=>
        int(0)
      }
    }

        

</div>

# See Also

RegexIterator::getPregFlags

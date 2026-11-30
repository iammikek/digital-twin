<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RegexIterator::\_\_construct

Create a new RegexIterator

# Description

<div data-wrapper="1" role="RegexIterator">

public

</div>

<div data-wrapper="1" role="RegexIterator">

RegexIterator::\_\_construct

</div>

<div data-wrapper="1" role="RegexIterator">

Iterator

</div>

<div data-wrapper="1" role="RegexIterator">

iterator

</div>

<div data-wrapper="1" role="RegexIterator">

string

</div>

<div data-wrapper="1" role="RegexIterator">

pattern

</div>

<div data-wrapper="1" role="RegexIterator">

int

</div>

<div data-wrapper="1" role="RegexIterator">

mode

</div>

<div data-wrapper="1" role="RegexIterator">

RegexIterator::MATCH

</div>

<div data-wrapper="1" role="RegexIterator">

int

</div>

<div data-wrapper="1" role="RegexIterator">

flags

</div>

<div data-wrapper="1" role="RegexIterator">

0

</div>

<div data-wrapper="1" role="RegexIterator">

int

</div>

<div data-wrapper="1" role="RegexIterator">

pregFlags

</div>

<div data-wrapper="1" role="RegexIterator">

0

</div>

Create a new `RegexIterator` which filters an Iterator using a regular expression.

# Parameters

`iterator`  
The iterator to apply this regex filter to.

`pattern`  
The regular expression to match.

`mode`  
Operation mode, see RegexIterator::setMode for a list of modes.

`flags`  
Special flags, see RegexIterator::setFlags for a list of available flags.

`pregFlags`  
The regular expression flags. These flags depend on the operation mode parameter:

| operation mode               | available flags       |
|------------------------------|-----------------------|
| `RegexIterator::ALL_MATCHES` | See `preg_match_all`. |
| `RegexIterator::GET_MATCH`   | See `preg_match`.     |
| `RegexIterator::MATCH`       | See `preg_match`.     |
| `RegexIterator::REPLACE`     | none.                 |
| `RegexIterator::SPLIT`       | See `preg_split`.     |

`RegexIterator` preg_flags

# Errors/Exceptions

Throws an `InvalidArgumentException` if the `pattern` argument is invalid.

# Examples

<div class="example">

<div class="title">

`RegexIterator::__construct` example

</div>

Creates a new RegexIterator that filters all strings that start with 'test'.

```
<?php
$arrayIterator = new ArrayIterator(array('test 1', 'another test', 'test 123'));
$regexIterator = new RegexIterator($arrayIterator, '/^test/');

foreach ($regexIterator as $value) {
    echo $value . "\n";
}
?>

    
```

    test 1
    test 123

        

</div>

# See Also

`preg_match`, `preg_match_all`, `preg_replace`, `preg_split`

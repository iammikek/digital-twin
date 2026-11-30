<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursiveregexiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveRegexIterator::\_\_construct

Creates a new RecursiveRegexIterator

# Description

<div data-wrapper="1" role="RecursiveRegexIterator">

public

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

RecursiveRegexIterator::\_\_construct

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

RecursiveIterator

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

iterator

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

string

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

pattern

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

int

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

mode

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

RecursiveRegexIterator::MATCH

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

int

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

flags

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

0

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

int

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

pregFlags

</div>

<div data-wrapper="1" role="RecursiveRegexIterator">

0

</div>

Creates a new regular expression iterator.

# Parameters

`iterator`  
The recursive iterator to apply this regex filter to.

`pattern`  
The regular expression to match.

`mode`  
Operation mode, see RegexIterator::setMode for a list of modes.

`flags`  
Special flags, see RegexIterator::setFlags for a list of available flags.

`pregFlags`  
The regular expression flags. These flags depend on the operation mode parameter:

| operation mode                        | available flags       |
|---------------------------------------|-----------------------|
| `RecursiveRegexIterator::ALL_MATCHES` | See `preg_match_all`. |
| `RecursiveRegexIterator::GET_MATCH`   | See `preg_match`.     |
| `RecursiveRegexIterator::MATCH`       | See `preg_match`.     |
| `RecursiveRegexIterator::REPLACE`     | none.                 |
| `RecursiveRegexIterator::SPLIT`       | See `preg_split`.     |

`RegexIterator` preg_flags

# Examples

<div class="example">

<div class="title">

`RecursiveRegexIterator::__construct` example

</div>

Creates a new RegexIterator that filters all strings that start with 'test'.

```
<?php
$rArrayIterator = new RecursiveArrayIterator(array('test1', array('tet3', 'test4', 'test5')));
$rRegexIterator = new RecursiveRegexIterator($rArrayIterator, '/^test/',
    RecursiveRegexIterator::ALL_MATCHES);

foreach ($rRegexIterator as $key1 => $value1) {

    if ($rRegexIterator->hasChildren()) {

        // print all children
        echo "Children: ";
        foreach ($rRegexIterator->getChildren() as $key => $value) {
            echo $value . " ";
        }
        echo "\n";
    } else {
        echo "No children\n";
    }

}
?>

    
```

    No children
    Children: test4 test5

        

</div>

# See Also

`preg_match`, `preg_match_all`, `preg_replace`, `preg_split`

<!-- Source: PHP Documentation, php/doc-en, reference/intl/spoofchecker/issuspicious.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Spoofchecker::isSuspicious

Checks if a given text contains any suspicious characters

# Description

    bool Spoofchecker::isSuspicious(string $string, [int $errorCode = null])

Checks if given string contains any suspicious characters like letters which are almost identical visually, but are Unicode characters from different sets.

# Parameters

`string`  
String to test.

`errorCode`  
This variable is set by-reference to `int` containing an error, if there was any.

# Return Values

Returns `true` if there are suspicious characters, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Spoofchecker::isSuspicious` example

</div>

```
<?php
$checker = new Spoofchecker();

$checker->isSuspicious('google.com'); // FALSE: only ASCII characters

$checker->isSuspicious('Рaypal.com'); // TRUE
// The first letter is from Cyrylic, not a regular latin "P"

    
```

</div>

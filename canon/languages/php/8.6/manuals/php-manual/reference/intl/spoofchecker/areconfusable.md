<!-- Source: PHP Documentation, php/doc-en, reference/intl/spoofchecker/areconfusable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Spoofchecker::areConfusable

Checks if given strings can be confused

# Description

    bool Spoofchecker::areConfusable(string $string1, string $string2, [int $errorCode = null])

Checks whether two given strings can easily be mistaken.

# Parameters

`string1`  
First string to check.

`string2`  
Second string to check.

`errorCode`  
This variable is set by-reference to `int` containing an error, if there was any.

# Return Values

Returns `true` if two given strings can be confused, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Spoofchecker::areConfusable` example

</div>

```
<?php
$checker = new Spoofchecker();

$checker->areConfusable('google.com', 'goog1e.com'); // true
// Lower l can be confused with digit one

$checker->areConfusable('google.com', 'g00g1e.com'); // false
// Zero (0) cannot be easily confused with "o" letter

    
```

</div>

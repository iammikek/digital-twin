<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/trim.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

trim

Strip whitespace (or other characters) from the beginning and end of a string

# Description

    string trim(string $string, [string $characters = " \f\n\r\t\v\x00"])

This function returns a string with whitespace stripped from the beginning and end of `string`. Without the second parameter, `trim` will strip these characters:

# Parameters

`string`  
The `string` that will be trimmed.

`characters`  

# Return Values

The trimmed string.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | The form feed character (`"\f"`) was added to the default value of `characters`. |

# Examples

<div class="example">

<div class="title">

Usage example of `trim`

</div>

```
<?php

$text   = "\t\tThese are a few words :) ...  ";
$binary = "\x09Example string\x0A";
$hello  = "Hello World";
var_dump($text, $binary, $hello);

print "\n";

$trimmed = trim($text);
var_dump($trimmed);

$trimmed = trim($text, " \t.");
var_dump($trimmed);

$trimmed = trim($hello, "Hdle");
var_dump($trimmed);

$trimmed = trim($hello, 'HdWr');
var_dump($trimmed);

// trim the ASCII control characters at the beginning and end of $binary
// (from 0 to 31 inclusive)
$clean = trim($binary, "\x00..\x1F");
var_dump($clean);

?>

    
```

    string(32) "        These are a few words :) ...  "
    string(16) "    Example string
    "
    string(11) "Hello World"

    string(28) "These are a few words :) ..."
    string(24) "These are a few words :)"
    string(5) "o Wor"
    string(9) "ello Worl"
    string(14) "Example string"

        

</div>

<div class="example">

<div class="title">

Trimming array values with `trim`

</div>

```
<?php
function trim_value(&$value) 
{ 
    $value = trim($value); 
}

$fruit = array('apple','banana ', ' cranberry ');
var_dump($fruit);

array_walk($fruit, 'trim_value');
var_dump($fruit);

?>

    
```

    array(3) {
      [0]=>
      string(5) "apple"
      [1]=>
      string(7) "banana "
      [2]=>
      string(11) " cranberry "
    }
    array(3) {
      [0]=>
      string(5) "apple"
      [1]=>
      string(6) "banana"
      [2]=>
      string(9) "cranberry"
    }


        

</div>

# Notes

> [!NOTE]
> Because `trim` trims characters from the beginning and end of a `string`, it may be confusing when characters are (or are not) removed from the middle. `trim('abc', 'bad')` removes both 'a' and 'b' because it trims 'a' thus moving 'b' to the beginning to also be trimmed. So, this is why it "works" whereas `trim('abc', 'b')` seemingly does not.

# See Also

ltrim

rtrim

str_replace

<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/tolower.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::tolower

Make Unicode character lowercase

# Description

    int IntlChar::tolower(int $codepoint)

The given character is mapped to its lowercase equivalent. If the character has no lowercase equivalent, the original character itself is returned.

# Parameters

`codepoint`  

# Return Values

Returns the Simple_Lowercase_Mapping of the code point, if any; otherwise the code point itself. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::tolower("A"));
var_dump(IntlChar::tolower("a"));
var_dump(IntlChar::tolower("Φ"));
var_dump(IntlChar::tolower("φ"));
var_dump(IntlChar::tolower("1"));
var_dump(IntlChar::tolower(ord("A")));
var_dump(IntlChar::tolower(ord("a")));
?>

   
```

        
    string(1) "a"
    string(1) "a"
    string(2) "φ"
    string(2) "φ"
    string(1) "1"
    int(97)
    int(97)

       

</div>

# See Also

`IntlChar::totitle`, `IntlChar::toupper`, `mb_strtolower`

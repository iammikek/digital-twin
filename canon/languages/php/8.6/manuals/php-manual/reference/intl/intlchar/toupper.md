<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/toupper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::toupper

Make Unicode character uppercase

# Description

    int IntlChar::toupper(int $codepoint)

The given character is mapped to its uppercase equivalent. If the character has no uppercase equivalent, the character itself is returned.

# Parameters

`codepoint`  

# Return Values

Returns the Simple_Uppercase_Mapping of the code point, if any; otherwise the code point itself.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::toupper("A"));
var_dump(IntlChar::toupper("a"));
var_dump(IntlChar::toupper("Φ"));
var_dump(IntlChar::toupper("φ"));
var_dump(IntlChar::toupper("1"));
var_dump(IntlChar::toupper(ord("A")));
var_dump(IntlChar::toupper(ord("a")));
?>

   
```

        
    string(1) "A"
    string(1) "A"
    string(2) "Φ"
    string(2) "Φ"
    string(1) "1"
    int(65)
    int(65)

       

</div>

# See Also

`IntlChar::tolower`, `IntlChar::totitle`, `mb_strtoupper`

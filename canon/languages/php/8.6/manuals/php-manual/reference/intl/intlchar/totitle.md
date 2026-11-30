<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/totitle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::totitle

Make Unicode character titlecase

# Description

    int IntlChar::totitle(int $codepoint)

The given character is mapped to its titlecase equivalent. If the character has no titlecase equivalent, the original character itself is returned.

# Parameters

`codepoint`  

# Return Values

Returns the Simple_Titlecase_Mapping of the code point, if any; otherwise the code point itself. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::totitle("Ǆ"));
var_dump(IntlChar::totitle("ǆ"));
var_dump(IntlChar::totitle("Φ"));
var_dump(IntlChar::totitle("φ"));
var_dump(IntlChar::totitle("1"));
var_dump(IntlChar::totitle("ᾳ"));
var_dump(IntlChar::totitle(ord("A")));
?>

   
```

        
    string(2) "ǅ"
    string(2) "ǅ"
    string(2) "Φ"
    string(2) "Φ"
    string(1) "1"
    string(3) "ᾼ"
    int(65)

       

</div>

# See Also

`IntlChar::tolower`, `IntlChar::toupper`, `IntlChar::istitle`, `mb_convert_case`

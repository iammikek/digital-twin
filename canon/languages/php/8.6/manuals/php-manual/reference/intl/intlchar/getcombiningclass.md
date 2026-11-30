<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getcombiningclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getCombiningClass

Get the combining class of a code point

# Description

    int IntlChar::getCombiningClass(int $codepoint)

Returns the combining class of the code point.

# Parameters

`codepoint`  

# Return Values

Returns the combining class of the character. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getCombiningClass("A"));
var_dump(IntlChar::getCombiningClass("\u{0334}"));
var_dump(IntlChar::getCombiningClass("\u{0358}"));
?>

   
```

        
    int(0)
    int(1)
    int(232)

       

</div>

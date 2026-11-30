<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getfc-nfkc-closure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getFC_NFKC_Closure

Get the FC_NFKC_Closure property for a code point

# Description

    string IntlChar::getFC_NFKC_Closure(int $codepoint)

Gets the FC_NFKC_Closure property string for a character.

# Parameters

`codepoint`  

# Return Values

Returns the FC_NFKC_Closure property string for the `codepoint`, or an empty string if there is none. Returns `null` or `false` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getFC_NFKC_Closure("\u{2121}"));
var_dump(IntlChar::getFC_NFKC_Closure("\u{1D2D}"));
?>

   
```

        
    string(3) "tel"
    string(2) "æ"

       

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getblockcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getBlockCode

Get the Unicode allocation block containing a code point

# Description

    int IntlChar::getBlockCode(int $codepoint)

Returns the Unicode allocation block that contains the character.

# Parameters

`codepoint`  

# Return Values

Returns the block value for `codepoint`. See the `IntlChar::BLOCK_CODE_*` constants for possible return values. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getBlockCode("A") === IntlChar::BLOCK_CODE_BASIC_LATIN);
var_dump(IntlChar::getBlockCode("Φ") === IntlChar::BLOCK_CODE_GREEK);
var_dump(IntlChar::getBlockCode("\u{2603}") === IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS);
?>

   
```

        
    bool(true)
    bool(true)
    bool(true)

       

</div>

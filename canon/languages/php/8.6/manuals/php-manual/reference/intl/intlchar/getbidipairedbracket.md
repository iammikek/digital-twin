<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getbidipairedbracket.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getBidiPairedBracket

Get the paired bracket character for a code point

# Description

    int IntlChar::getBidiPairedBracket(int $codepoint)

Maps the specified character to its paired bracket character.

For `IntlChar::PROPERTY_BIDI_PAIRED_BRACKET_TYPE !== IntlChar::BPT_NONE`, this is the same as `IntlChar::charMirror`. Otherwise `codepoint` itself is returned.

# Parameters

`codepoint`  

# Return Values

Returns the paired bracket code point, or `codepoint` itself if there is no such mapping. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getBidiPairedBracket(91));
var_dump(IntlChar::getBidiPairedBracket('['));
?>

   
```

        
    int(93)
    string(1) "]"

       

</div>

# Notes

> [!NOTE]
> This method is available as of ICU version 52.

# See Also

`IntlChar::charMirror`, `IntlChar::PROPERTY_BIDI_PAIRED_BRACKET`, `IntlChar::PROPERTY_BIDI_PAIRED_BRACKET_TYPE`

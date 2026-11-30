<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isgraph.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isgraph

Check if code point is a graphic character

# Description

    bool IntlChar::isgraph(int $codepoint)

Determines whether the specified code point is a "graphic" character (printable, excluding spaces).

`true` for all characters except those with general categories "Cc" (control codes), "Cf" (format controls), "Cs" (surrogates), "Cn" (unassigned), and "Z" (separators).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a "graphic" character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isgraph("A"));
var_dump(IntlChar::isgraph("1"));
var_dump(IntlChar::isgraph("\u{2603}"));
var_dump(IntlChar::isgraph("\n"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

`ctype_graph`

<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/ispunct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::ispunct

Check if code point is punctuation character

# Description

    bool IntlChar::ispunct(int $codepoint)

Determines whether the specified code point is a punctuation character.

`true` for characters with general categories "P" (punctuation).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a punctuation character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::ispunct("."));
var_dump(IntlChar::ispunct(","));
var_dump(IntlChar::ispunct("\n"));
var_dump(IntlChar::ispunct("$"));

   
```

        
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`ctype_punct`

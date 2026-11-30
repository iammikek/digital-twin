<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/istitle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::istitle

Check if code point is a titlecase letter

# Description

    bool IntlChar::istitle(int $codepoint)

Determines whether the specified code point is a titlecase letter.

`true` for general category "Lt" (titlecase letter).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a titlecase letter, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
// Latin Capital Letter Dz with Caron U+01C4
var_dump(IntlChar::istitle("Ǆ"));
// Latin Capital Letter D with Small Letter Z with Caron U+01C5
var_dump(IntlChar::istitle("ǅ"));
// Latin Small Letter Dz with Caron U+01C6
var_dump(IntlChar::istitle("ǆ"));

// Greek Capital Letter Alpha with Prosgegrammeni U+1FBC
var_dump(IntlChar::istitle("ᾼ"));
// Greek Small Letter Alpha with Ypogegrammeni U+1FB3
var_dump(IntlChar::istitle("ᾳ"));
// Greek Capital Letter Alpha U+0391
var_dump(IntlChar::istitle("Α"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(false)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isupper`, `IntlChar::islower`, `IntlChar::totitle`

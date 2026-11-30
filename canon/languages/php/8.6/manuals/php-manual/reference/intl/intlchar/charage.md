<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/charage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::charAge

Get the "age" of the code point

# Description

    array IntlChar::charAge(int $codepoint)

Gets the "age" of the code point.

The "age" is the Unicode version when the code point was first designated (as a non-character or for Private Use) or assigned a character. This can be useful to avoid emitting code points to receiving processes that do not accept newer characters.

# Parameters

`codepoint`  

# Return Values

The Unicode version number, as an `array`. For example, version *1.3.31.2* would be represented as `[1, 3, 31, 2]`. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::charage("\u{2603}"));
var_dump(IntlChar::charage("\u{1F576}"));
?>

   
```

        
    array(4) {
      [0]=>
      int(1)
      [1]=>
      int(1)
      [2]=>
      int(0)
      [3]=>
      int(0)
    }
    array(4) {
      [0]=>
      int(7)
      [1]=>
      int(0)
      [2]=>
      int(0)
      [3]=>
      int(0)
    }

       

</div>

# See Also

`IntlChar::getUnicodeVersion`, `IntlChar::getIntPropertyMinValue`, `IntlChar::getIntPropertyValue`

<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isjavaspacechar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isJavaSpaceChar

Check if code point is a space character according to Java

# Description

    bool IntlChar::isJavaSpaceChar(int $codepoint)

Determine if the specified code point is a space character according to Java.

`true` for characters with general categories "Z" (separators), which does not include control codes (e.g., TAB or Line Feed).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a space character according to Java, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isJavaSpaceChar("A"));
var_dump(IntlChar::isJavaSpaceChar(" "));
var_dump(IntlChar::isJavaSpaceChar("\n"));
var_dump(IntlChar::isJavaSpaceChar("\t"));
var_dump(IntlChar::isJavaSpaceChar("\u{00A0}"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(false)
    bool(false)
    bool(true)

       

</div>

# See Also

`IntlChar::isspace`, `IntlChar::isWhitespace`, `IntlChar::isUWhiteSpace`

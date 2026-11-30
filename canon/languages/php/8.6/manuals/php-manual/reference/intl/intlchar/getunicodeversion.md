<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getunicodeversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getUnicodeVersion

Get the Unicode version

# Description

    array IntlChar::getUnicodeVersion()

Gets the Unicode version information.

The version array is filled in with the version information for the Unicode standard that is currently used by ICU. For example, Unicode version 3.1.1 is represented as an array with the values `[3, 1, 1, 0]`.

# Parameters

# Return Values

An array containing the Unicode version number.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getUnicodeVersion());
?>

   
```

        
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

`IntlChar::charAge`

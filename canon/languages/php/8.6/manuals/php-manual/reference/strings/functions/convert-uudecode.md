<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/convert-uudecode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

convert_uudecode

Decode a uuencoded string

# Description

    string convert_uudecode(string $string)

`convert_uudecode` decodes a uuencoded string.

> [!NOTE]
> `convert_uudecode` neither accepts the `begin` nor the `end` line, which are part of uuencoded *files*.

# Parameters

`string`  
The uuencoded data.

# Return Values

Returns the decoded data as a string .

# Examples

<div class="example">

<div class="title">

`convert_uudecode` example

</div>

```
<?php
echo convert_uudecode("+22!L;W9E(%!(4\"$`\n`");
?>

    
```

    I love PHP!

        

</div>

# See Also

`convert_uuencode`

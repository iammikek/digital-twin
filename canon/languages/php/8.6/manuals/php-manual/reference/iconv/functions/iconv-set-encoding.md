<!-- Source: PHP Documentation, php/doc-en, reference/iconv/functions/iconv-set-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iconv_set_encoding

Set current setting for character encoding conversion

# Description

    bool iconv_set_encoding(string $type, string $encoding)

Changes the value of the internal configuration variable specified by `type` to `encoding`.

# Parameters

`type`  
The value of `type` can be any one of these: input_encoding, output_encoding, internal_encoding

`encoding`  
The character set.

# Return Values

# Examples

<div class="example">

<div class="title">

`iconv_set_encoding` example

</div>

```
<?php
iconv_set_encoding("internal_encoding", "UTF-8");
iconv_set_encoding("output_encoding", "ISO-8859-1");
?>

    
```

</div>

# See Also

`iconv_get_encoding`, `ob_iconv_handler`

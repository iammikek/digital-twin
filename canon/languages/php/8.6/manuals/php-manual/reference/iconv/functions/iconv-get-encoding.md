<!-- Source: PHP Documentation, php/doc-en, reference/iconv/functions/iconv-get-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iconv_get_encoding

Retrieve internal configuration variables of iconv extension

# Description

    array iconv_get_encoding([string $type = "all"])

Retrieve internal configuration variables of iconv extension.

# Parameters

`type`  
The value of the optional `type` can be: all, input_encoding, output_encoding, internal_encoding

# Return Values

Returns the current value of the internal configuration variable if successful.

If `type` is omitted or set to "all", `iconv_get_encoding` returns an array that stores all these variables.

# Examples

<div class="example">

<div class="title">

`iconv_get_encoding` example

</div>

```
<pre>
<?php
iconv_set_encoding("internal_encoding", "UTF-8");
iconv_set_encoding("output_encoding", "ISO-8859-1");
var_dump(iconv_get_encoding('all'));
?>
</pre>

    
```

    Array
    (
        [input_encoding] => ISO-8859-1
        [output_encoding] => ISO-8859-1
        [internal_encoding] => UTF-8
    )


        

</div>

# See Also

`iconv_set_encoding`, `ob_iconv_handler`

<!-- Source: PHP Documentation, php/doc-en, reference/recode/functions/recode-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

recode_string

Recode a string according to a recode request

# Description

    string recode_string(string $request, string $string)

Recode the string `string` according to the recode request `request`.

# Parameters

`request`  
The desired recode request type

`string`  
The `string` to be recoded

# Return Values

Returns the recoded `string` or `false`, if unable to perform the recode request.

# Examples

<div class="example">

<div class="title">

Basic `recode_string` example

</div>

```
<?php
echo recode_string("us..flat", "The following character has a diacritical mark: á");
?>


   
```

</div>

# Notes

A simple recode request may be "lat1..iso646-de".

# See Also

The GNU Recode documentation of your installation for detailed instructions about recode requests.

mb_convert_encoding

UConverter::transcode

iconv

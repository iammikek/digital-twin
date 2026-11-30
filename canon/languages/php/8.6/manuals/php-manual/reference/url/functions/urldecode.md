<!-- Source: PHP Documentation, php/doc-en, reference/url/functions/urldecode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

urldecode

Decodes URL-encoded string

# Description

    string urldecode(string $string)

Decodes any `%##` encoding in the given string. Plus symbols ('`+`') are decoded to a space character.

# Parameters

`string`  
The string to be decoded.

# Return Values

Returns the decoded string.

# Examples

<div class="example">

<div class="title">

`urldecode` example

</div>

```
<?php
$query = "my=apples&are=green+and+red";

foreach (explode('&', $query) as $chunk) {
    $param = explode("=", $chunk);

    if ($param) {
        printf("Value for parameter \"%s\" is \"%s\"<br/>\n", urldecode($param[0]), urldecode($param[1]));
    }
}
?>

    
```

</div>

# Notes

> [!WARNING]
> The superglobals `$_GET` and `$_REQUEST` are already decoded. Using `urldecode` on an element in `$_GET` or `$_REQUEST` could have unexpected and dangerous results.

# See Also

`urlencode`, `rawurlencode`, `rawurldecode`, [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986)

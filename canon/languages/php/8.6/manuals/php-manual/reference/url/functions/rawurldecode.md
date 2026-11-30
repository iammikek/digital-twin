<!-- Source: PHP Documentation, php/doc-en, reference/url/functions/rawurldecode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rawurldecode

Decode URL-encoded strings

# Description

    string rawurldecode(string $string)

Returns a string in which the sequences with percent (`%`) signs followed by two hex digits have been replaced with literal characters.

# Parameters

`string`  
The URL to be decoded.

# Return Values

Returns the decoded URL, as a string.

# Examples

<div class="example">

<div class="title">

`rawurldecode` example

</div>

```
<?php

echo rawurldecode('foo%20bar%40baz'); // foo bar@baz

?>

    
```

</div>

# Notes

> [!NOTE]
> `rawurldecode` does not decode plus symbols ('+') into spaces. `urldecode` does.

# See Also

`rawurlencode`, `urldecode`, `urlencode`, [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986)

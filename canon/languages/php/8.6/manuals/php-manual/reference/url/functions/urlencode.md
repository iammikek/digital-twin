<!-- Source: PHP Documentation, php/doc-en, reference/url/functions/urlencode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

urlencode

URL-encodes string

# Description

    string urlencode(string $string)

This function is convenient when encoding a string to be used in a query part of a URL, as a convenient way to pass variables to the next page.

# Parameters

`string`  
The string to be encoded.

# Return Values

Returns a string in which all non-alphanumeric characters except `-_.` have been replaced with a percent (`%`) sign followed by two hex digits and spaces encoded as plus (`+`) signs. It is encoded the same way that the posted data from a WWW form is encoded, that is the same way as in `application/x-www-form-urlencoded` media type. This differs from the [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986) encoding (see `rawurlencode`) in that for historical reasons, spaces are encoded as plus (+) signs.

# Examples

<div class="example">

<div class="title">

`urlencode` example

</div>

```
<?php
$userinput = 'Data123!@-_ +';
echo "UserInput: $userinput\n";
echo '<a href="mycgi?foo=', urlencode($userinput), '">';
?>

    
```

```
UserInput: Data123!@-_ +
<a href="mycgi?foo=Data123%21%40-_+%2B">

    
```

</div>

<div class="example">

<div class="title">

`urlencode` and `htmlentities` example

</div>

```
<?php
$foo = 'Data123!@-_ +';
$bar = "Not the same content as $foo";
echo "foo: $foo\n";
echo "bar: $bar\n";
$query_string = 'foo=' . urlencode($foo) . '&bar=' . urlencode($bar);
echo '<a href="mycgi?' . htmlentities($query_string) . '">';
?>

    
```

```
foo: Data123!@-_ +
bar: Not the same content as Data123!@-_ +
<a href="mycgi?foo=Data123%21%40-_+%2B&amp;bar=Not+the+same+content+as+Data123%21%40-_+%2B">

    
```

</div>

# Notes

> [!NOTE]
> Be careful about variables that may match HTML entities. Things like &amp, &copy and &pound are parsed by the browser and the actual entity is used instead of the desired variable name. This is an obvious hassle that the W3C has been telling people about for years. The reference is here: <https://www.w3.org/TR/html4/appendix/notes.html#h-B.2.2>.
>
> PHP supports changing the argument separator to the W3C-suggested semi-colon through the arg_separator .ini directive. Unfortunately most user agents do not send form data in this semi-colon separated format. A more portable way around this is to use \&amp; instead of & as the separator. You don't need to change PHP's arg_separator for this. Leave it as &, but simply encode your URLs using `htmlentities` or `htmlspecialchars`.

# See Also

`urldecode`, `htmlentities`, `rawurlencode`, `rawurldecode`, [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986)

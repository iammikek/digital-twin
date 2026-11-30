<!-- Source: PHP Documentation, php/doc-en, reference/url/functions/rawurlencode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rawurlencode

URL-encode according to RFC 3986

# Description

    string rawurlencode(string $string)

Encodes the given string according to [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986).

# Parameters

`string`  
The URL to be encoded.

# Return Values

Returns a string in which all non-alphanumeric characters except `-_.~` have been replaced with a percent (`%`) sign followed by two hex digits. This is the encoding described in [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986) for protecting literal characters from being interpreted as special URL delimiters, and for protecting URLs from being mangled by transmission media with character conversions (like some email systems).

# Examples

<div class="example">

<div class="title">

including a password in an FTP URL

</div>

```
<?php
echo '<a href="ftp://user:', rawurlencode('foo @+%/'),
     '@ftp.example.com/x.txt">';
?>

    
```

```
<a href="ftp://user:foo%20%40%2B%25%2F@ftp.example.com/x.txt">

    
```

</div>

Or, if you pass information in a PATH_INFO component of the URL:

<div class="example">

<div class="title">

`rawurlencode` example 2

</div>

```
<?php
echo '<a href="http://example.com/department_list_script/',
    rawurlencode('sales and marketing/Miami'), '">';
?>

    
```

```
<a href="http://example.com/department_list_script/sales%20and%20marketing%2FMiami">

    
```

</div>

# See Also

`rawurldecode`, `urldecode`, `urlencode`, [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986)

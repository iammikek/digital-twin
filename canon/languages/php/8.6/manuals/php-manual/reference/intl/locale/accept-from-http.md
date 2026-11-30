<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/accept-from-http.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::acceptFromHttp

locale_accept_from_http

Tries to find out best available locale based on HTTP "Accept-Language" header

# Description

    string Locale::acceptFromHttp(string $header)

    string locale_accept_from_http(string $header)

Tries to find locale that can satisfy the language list that is requested by the HTTP "Accept-Language" header.

# Parameters

`header`  
The string containing the "Accept-Language" header according to format in RFC 2616.

# Return Values

The corresponding locale identifier.

Returns `false` when the length of `header` exceeds `INTL_MAX_LOCALE_LEN`.

# Examples

<div class="example">

<div class="title">

`locale_accept_from_http` example

</div>

```
    
<?php
$locale = locale_accept_from_http($_SERVER['HTTP_ACCEPT_LANGUAGE']);
echo $locale;
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$locale = Locale::acceptFromHttp($_SERVER['HTTP_ACCEPT_LANGUAGE']);
echo $locale;
?>

   
```

</div>

    en_US

      

# See Also

`locale_lookup`

<!-- Source: PHP Documentation, php/doc-en, language/wrappers/http.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_wrapper">

http://

</div>

<div data-wrapper="1" role="stream_wrapper">

https://

</div>

<div data-wrapper="1" role="stream_wrapper">

Accessing HTTP(s) URLs

</div>

# Description

<div data-wrapper="1" role="stream_wrapper">

Allows read-only access to files/resources via HTTP. By default, a HTTP 1.0 GET is used. A `Host:` header is sent with the request to handle name-based virtual hosts. If you have configured a [user_agent](#ini.user-agent) string using your `php.ini` file or the stream context, it will also be included in the request.

</div>

<div data-wrapper="1" role="stream_wrapper">

The stream allows access to the *body* of the resource; the headers are stored in the `$http_response_header` variable.

</div>

<div data-wrapper="1" role="stream_wrapper">

If it's important to know the URL of the resource where your document came from (after all redirects have been processed), you'll need to process the series of response headers returned by the stream.

</div>

<div data-wrapper="1" role="stream_wrapper">

The [from](#ini.from) directive will be used for the `From:` header if set and not overwritten by the [???](#context).

</div>

# Usage

<div data-wrapper="1" role="stream_wrapper">

- `http://example.com`

- `http://example.com/file.php?var1=val1&var2=val2`

- `http://user:password@example.com`

- `https://example.com`

- `https://example.com/file.php?var1=val1&var2=val2`

- `https://user:password@example.com`

</div>

# Options

| Attribute                                             | Supported |
|-------------------------------------------------------|-----------|
| Restricted by [allow_url_fopen](#ini.allow-url-fopen) | Yes       |
| Allows Reading                                        | Yes       |
| Allows Writing                                        | No        |
| Allows Appending                                      | No        |
| Allows Simultaneous Reading and Writing               | N/A       |
| Supports `stat`                                       | No        |
| Supports `unlink`                                     | No        |
| Supports `rename`                                     | No        |
| Supports `mkdir`                                      | No        |
| Supports `rmdir`                                      | No        |

Wrapper Summary {role="stream_wrapper"}

# Examples

<div id="wrappers.http.example.basic" class="example" role="stream_wrapper">

<div class="title">

Detecting which URL we ended up on after redirects

</div>

```
<?php
$url = 'http://www.example.com/redirecting_page.php';

$fp = fopen($url, 'r');

$meta_data = stream_get_meta_data($fp);
foreach ($meta_data['wrapper_data'] as $response) {

    /* Were we redirected? */
    if (strtolower(substr($response, 0, 10)) == 'location: ') {

        /* update $url with where we were redirected to */
        $url = substr($response, 10);
    }

}

?>

   
```

</div>

# Notes

> [!NOTE]
> HTTPS is only supported when the [openssl](#book.openssl) extension is enabled.

<div data-wrapper="1" role="stream_wrapper">

HTTP connections are read-only; writing data or copying files to an HTTP resource is not supported.

</div>

<div data-wrapper="1" role="stream_wrapper">

Sending *POST* and *PUT* requests, for example, can be done with the help of [HTTP Contexts](#context.http).

</div>

# See Also

<div data-wrapper="1" role="stream_wrapper">

\$http_response_header

</div>

<div data-wrapper="1" role="stream_wrapper">

stream_get_meta_data

</div>

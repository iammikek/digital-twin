<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-output-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_output_handler

Callback function converts character encoding in output buffer

# Description

    string mb_output_handler(string $string, int $status)

`mb_output_handler` is `ob_start` callback function. `mb_output_handler` converts characters in the output buffer from internal character encoding to HTTP output character encoding.

# Parameters

`string`  
The contents of the output buffer.

`status`  
The status of the output buffer.

# Return Values

The converted `string`.

# Examples

<div class="example">

<div class="title">

`mb_output_handler` example

</div>

```
<?php
mb_http_output("UTF-8");
ob_start("mb_output_handler");
?>

    
```

</div>

# Notes

> [!NOTE]
> If you want to output binary data, such as an image, a Content-Type: header must be set using `header` before any binary data is sent to the client (e.g. header("Content-Type: image/png")). If Content-Type: header is sent, output character encoding conversion will not be performed.
>
> Note that if 'Content-Type: text/\*' is sent, the content body is regarded as text; conversion will take place.

# See Also

`ob_start`

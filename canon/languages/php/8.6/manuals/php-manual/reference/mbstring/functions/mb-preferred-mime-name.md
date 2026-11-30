<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-preferred-mime-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_preferred_mime_name

Get MIME charset string

# Description

    string mb_preferred_mime_name(string $encoding)

Get a MIME charset `string` for a specific encoding.

# Parameters

`encoding`  
The encoding being checked.

# Return Values

The MIME `charset` `string` for character encoding `encoding`, or `false` if no charset is preferred for the given `encoding`.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`mb_preferred_mime_name` example

</div>

```
<?php
$outputenc = "sjis-win";
mb_http_output($outputenc);
ob_start("mb_output_handler");
header("Content-Type: text/html; charset=" . mb_preferred_mime_name($outputenc));
?>

    
```

</div>

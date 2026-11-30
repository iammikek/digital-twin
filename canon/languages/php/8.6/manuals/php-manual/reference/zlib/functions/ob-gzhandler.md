<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/ob-gzhandler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_gzhandler

ob_start callback function to gzip output buffer

# Description

    string ob_gzhandler(string $data, int $flags)

`ob_gzhandler` is intended to be used as a callback function for `ob_start` to help facilitate sending gz-encoded data to web browsers that support compressed web pages. Before `ob_gzhandler` actually sends compressed data, it determines what type of content encoding the browser will accept ("gzip", "deflate" or none at all) and will return its output accordingly. All browsers are supported since it's up to the browser to send the correct header saying that it accepts compressed web pages. If a browser doesn't support compressed pages this function returns `false`.

# Parameters

`data`  

`flags`  

# Return Values

# Examples

<div class="example">

<div class="title">

`ob_gzhandler` example

</div>

```
<?php

ob_start("ob_gzhandler");

?>
<html>
<body>
<p>This should be a compressed page.</p>
</body>
</html>

    
```

</div>

# Notes

> [!NOTE]
> `ob_gzhandler` requires the [zlib](#ref.zlib) extension.

> [!NOTE]
> You cannot use both `ob_gzhandler` and [zlib.output_compression](#ini.zlib.output-compression). Also note that using [ zlib.output_compression](#ini.zlib.output-compression) is preferred over `ob_gzhandler`.

# See Also

`ob_start`, `ob_end_flush`

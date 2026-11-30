<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-get-transports.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_get_transports

Retrieve list of registered socket transports

# Description

    array stream_get_transports()

Returns an indexed array containing the name of all socket transports available on the running system.

# Parameters

# Return Values

Returns an indexed array of socket transports names.

# Examples

<div class="example">

<div class="title">

Using `stream_get_transports`

</div>

```
<?php
$xportlist = stream_get_transports();
print_r($xportlist);
?>

    
```

    Array (
      [0] => tcp
      [1] => udp
      [2] => unix
      [3] => udg
    )

        

</div>

# See Also

stream_get_filters

stream_get_wrappers

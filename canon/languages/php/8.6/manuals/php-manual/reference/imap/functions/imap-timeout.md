<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-timeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_timeout

Set or fetch imap timeout

# Description

    int imap_timeout(int $timeout_type, [int $timeout = -1])

Sets or fetches the imap timeout.

# Parameters

`timeout_type`  
One of the following: `IMAP_OPENTIMEOUT`, `IMAP_READTIMEOUT`, `IMAP_WRITETIMEOUT`, or `IMAP_CLOSETIMEOUT`.

`timeout`  
The timeout, in seconds.

# Return Values

If the `timeout` parameter is set, this function returns `true` on success and `false` on failure.

If `timeout` is not provided or evaluates to -1, the current timeout value of `timeout_type` is returned as an integer.

# Examples

<div class="example">

<div class="title">

`imap_timeout` example

</div>

```
<?php

echo "The current read timeout is " . imap_timeout(IMAP_READTIMEOUT) . "\n";

?>

    
```

</div>

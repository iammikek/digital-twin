<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/time.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

time

Return current Unix timestamp

# Description

    int time()

Returns the current time measured in the number of seconds since the Unix Epoch (January 1 1970 00:00:00 GMT).

> [!NOTE]
> Unix timestamps do not contain any information with regards to any local timezone. It is recommended to use the `DateTimeImmutable` class for handling date and time information in order to avoid the pitfalls that come with just Unix timestamps.

# Parameters

# Return Values

Returns the current timestamp.

# Examples

<div class="example">

<div class="title">

`time` example

</div>

```
<?php
echo 'Now: '. time();

    
```

    Now: 1660338149

        

</div>

# Notes

> [!TIP]
> Timestamp of the start of the request is available in `$_SERVER['REQUEST_TIME']`.

# See Also

`DateTimeImmutable`, `date`, `microtime`

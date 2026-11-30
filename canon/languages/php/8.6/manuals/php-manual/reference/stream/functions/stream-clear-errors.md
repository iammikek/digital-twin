<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-clear-errors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_clear_errors

Discards the stored stream errors

# Description

    void stream_clear_errors()

Discards the errors that `stream_last_errors` would return.

As stored errors are kept until another operation stores errors, clearing them before an operation makes it possible to tell afterwards whether that operation stored any.

# Parameters

# Return Values

# Examples

<div id="stream-clear-errors.example.basic" class="example">

<div class="title">

`stream_clear_errors` example

</div>

```
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Silent,
    ],
]);

fopen('/nonexistent/file.txt', 'r', false, $context);
var_dump(count(stream_last_errors()));

stream_clear_errors();
var_dump(count(stream_last_errors()));

   
```

    int(1)
    int(0)

       

</div>

# See Also

stream_last_errors

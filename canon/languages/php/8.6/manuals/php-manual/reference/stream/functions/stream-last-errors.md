<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-last-errors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_last_errors

Returns the stored errors of the most recent stream operation

# Description

    array stream_last_errors()

Returns the errors that were stored by the most recent stream operation that stored any. Which errors an operation stores is controlled by the [`error_store`](#context.stream.error-store) and [`error_mode`](#context.stream.error-mode) stream context options. With the default options no errors are stored.

The stored errors are replaced when a later operation stores errors. They are kept when a later operation succeeds or does not store its errors, and can be discarded with `stream_clear_errors`.

# Parameters

# Return Values

Returns a list of StreamError objects in the order in which the errors were reported, or an empty array if no errors are stored.

# Examples

<div id="stream-last-errors.example.basic" class="example">

<div class="title">

`stream_last_errors` example

</div>

```
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Silent,
    ],
]);

$stream = fopen('/nonexistent/file.txt', 'r', false, $context);
var_dump($stream);

foreach (stream_last_errors() as $error) {
    echo $error->code->name, ': ', $error->message, PHP_EOL;
}

   
```

    bool(false)
    OpenFailed: Failed to open stream: No such file or directory

       

</div>

# See Also

stream_clear_errors

StreamError

StreamException::getErrors

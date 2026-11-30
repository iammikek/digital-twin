<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamexception/geterrors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

StreamException::getErrors

Returns the errors of the failed stream operation

# Description

    array StreamException::getErrors()

Returns all errors reported by the stream operation that threw the exception, both terminating and non-terminating.

# Parameters

# Return Values

Returns a list of StreamError objects in the order in which the errors were reported.

# Examples

<div id="streamexception.geterrors.example.basic" class="example">

<div class="title">

StreamException::getErrors example

</div>

```
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Exception,
    ],
]);

try {
    $stream = fopen('/nonexistent/file.txt', 'r', false, $context);
} catch (StreamException $exception) {
    echo $exception->getMessage(), PHP_EOL;

    foreach ($exception->getErrors() as $error) {
        echo $error->wrapperName, ': ', $error->code->name, PHP_EOL;
    }
}

   
```

    Failed to open stream: No such file or directory
    plainfile: OpenFailed

       

</div>

# See Also

stream_last_errors

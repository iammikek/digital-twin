<!-- Source: PHP Documentation, php/doc-en, language/context/stream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_context_option">

Stream context options

</div>

<div data-wrapper="1" role="stream_context_option">

Stream error handling context option listing

</div>

# Description

<div data-wrapper="1" role="stream_context_option">

The options under the `stream` key are available for all wrappers. They control how the errors of stream operations that use the context are reported. See [???](#stream.errors) for an overview.

</div>

# Options

<div data-wrapper="1" role="stream_context_option">

`error_mode` `StreamErrorMode`  
How errors are reported: as diagnostics such as `E_WARNING` (`StreamErrorMode::Error`), by throwing a StreamException for terminating errors (`StreamErrorMode::Exception`), or not at all (`StreamErrorMode::Silent`).

Defaults to `StreamErrorMode::Error`.

`error_store` `StreamErrorStore`  
Which errors are stored for retrieval with `stream_last_errors`.

Defaults to `StreamErrorStore::Auto`, which stores no errors with `StreamErrorMode::Error`, the non-terminating errors with `StreamErrorMode::Exception`, and all errors with `StreamErrorMode::Silent`.

`error_handler` `callable`  
A callback that is called once for every operation that reported errors, with the following signature:

    void handler(array $errors)

`errors`  
A list of StreamError objects with all errors of the operation, in the order in which they were reported.

The handler is called regardless of `error_store`, after the errors have been reported as diagnostics. It is not called if a StreamException is thrown. Its return value is ignored.

</div>

# Errors/Exceptions

<div data-wrapper="1" role="stream_context_option">

The values of these options are not validated when the context is created. If an operation reports an error and `error_mode` is not a StreamErrorMode, `error_store` is not a StreamErrorStore, or `error_handler` is not a valid `callable`, a TypeError is thrown.

</div>

# Changelog

| Version | Description                                            |
|---------|--------------------------------------------------------|
| 8.6.0   | Added `error_mode`, `error_store` and `error_handler`. |

# Notes

> [!NOTE]
> These options cannot be set with `stream_context_set_default`, which throws a ValueError if these options are passed.

> [!NOTE]
> Only errors of the stream layer are affected. Other errors of a function, such as a ValueError or TypeError for an invalid argument, are thrown as usual.

# Examples

<div id="context.stream.example.exception" class="example" role="stream_context_option">

<div class="title">

Throwing exceptions for stream errors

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

<div id="context.stream.example.silent" class="example" role="stream_context_option">

<div class="title">

Retrieving errors without diagnostics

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

<div id="context.stream.example.handler" class="example" role="stream_context_option">

<div class="title">

Receiving errors in an error handler

</div>

```
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Silent,
        'error_store' => StreamErrorStore::None,
        'error_handler' => function (array $errors): void {
            print_r($errors);
        },
    ],
]);

fopen('/nonexistent/file.txt', 'r', false, $context);

   
```

    Array
    (
        [0] => StreamError Object
            (
                [code] => StreamErrorCode Enum
                    (
                        [name] => OpenFailed
                    )

                [message] => Failed to open stream: No such file or directory
                [wrapperName] => plainfile
                [severity] => 2
                [terminating] => 1
            )

    )

       

</div>

# See Also

<div data-wrapper="1" role="stream_context_option">

stream_context_create

</div>

<div data-wrapper="1" role="stream_context_option">

stream_last_errors

</div>

<div data-wrapper="1" role="stream_context_option">

StreamError

</div>

<div data-wrapper="1" role="stream_context_option">

StreamException

</div>

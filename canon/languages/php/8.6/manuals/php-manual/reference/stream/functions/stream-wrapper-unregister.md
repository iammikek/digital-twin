<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-wrapper-unregister.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_wrapper_unregister

Unregister a URL wrapper

# Description

    bool stream_wrapper_unregister(string $protocol)

Allows you to disable an already defined stream wrapper. Once the wrapper has been disabled you may override it with a user-defined wrapper using `stream_wrapper_register` or re-enable it later on with `stream_wrapper_restore`.

# Parameters

`protocol`  

# Return Values

<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-isatty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_isatty

Check if a stream is a TTY

# Description

    bool stream_isatty(resource $stream)

Determines if stream `stream` refers to a valid terminal type device. This is a more portable version of `posix_isatty`, since it works on Windows systems too.

# Parameters

`stream`  

# Return Values

# Examples

<div class="example">

<div class="title">

`stream_isatty` example

</div>

This command can be used to determine if a standard output / standard error stream is redirected to a file.

```
     php -r "var_export(stream_isatty(STDERR));"
    
```

         true
        

```
     php -r "var_export(stream_isatty(STDERR));" 2>output.txt
    
```

         false
        

</div>

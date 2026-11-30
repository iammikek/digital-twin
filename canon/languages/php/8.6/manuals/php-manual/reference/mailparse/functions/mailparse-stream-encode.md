<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/functions/mailparse-stream-encode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mailparse_stream_encode

Streams data from source file pointer, apply encoding and write to destfp

# Description

    bool mailparse_stream_encode(resource $sourcefp, resource $destfp, string $encoding)

Streams data from the source file pointer, apply `encoding` and write to the destination file pointer.

# Parameters

`sourcefp`  
A valid file handle. The file is streamed through the parser.

`destfp`  
The destination file handle in which the encoded data will be written.

`encoding`  
One of the character encodings supported by the [mbstring](#ref.mbstring) module.

# Return Values

# Examples

<div class="example">

<div class="title">

`mailparse_stream_encode` example

</div>

```
<?php

// email.eml contents: hello, this is some text=hello.
$fp = fopen('email.eml', 'r');

$dest = tmpfile();

mailparse_stream_encode($fp, $dest, "quoted-printable");

rewind($dest);

// Display new file contents
fpassthru($dest);

?>

   
```

    hello, this is some text=3Dhello.

       

</div>

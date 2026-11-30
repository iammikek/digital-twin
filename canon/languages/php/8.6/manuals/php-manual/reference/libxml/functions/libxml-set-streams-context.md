<!-- Source: PHP Documentation, php/doc-en, reference/libxml/functions/libxml-set-streams-context.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

libxml_set_streams_context

Set the streams context for the next libxml document load or write

# Description

    void libxml_set_streams_context(resource $context)

Sets the streams context for the next libxml document load or write.

# Parameters

`context`  
The stream context resource (created with `stream_context_create`)

# Return Values

# Errors/Exceptions

Throws a `TypeError` when a non-stream resource is passed to `context`.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `libxml_set_streams_context` now throws a TypeError when a non-stream resource is passed to `context`, instead of throwing later when the context is used. |

# Examples

<div class="example">

<div class="title">

A `libxml_set_streams_context` example

</div>

```
<?php
$opts = [
    'http' => [
        'user_agent' => 'PHP libxml agent',
    ]
];

$context = stream_context_create($opts);
libxml_set_streams_context($context);

// request a file through HTTP
$dom = new DOMDocument;
$doc = $dom->load('http://www.example.com/file.xml');
?>

    
```

</div>

# See Also

`stream_context_create`
